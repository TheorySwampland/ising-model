# Localization of all native components carrying a fixed even number of marks

Ising 3.3.2. Research batch 108, 2026-10-12 UTC. Formation author: `thermal_frontier`.
Root posed the all-marked-component question after the HF review and,
during formation, checked the positive two-current meaning of the
inherited screen and the ghost normalization used below. Those exchanges
are formation participation, not independent review. This proof has received its own complete independent review by
`component_localization_review`; see [the exact review and reception](review-even-source-component-localization.md).
Root read both complete bodies and accepts their stated proof boundary.
Root is a formation participant and is not counted as an independent reviewer.

Fix an integer \(m\ge1\). The native experiment here retains every
odd-edge component of one original current that contains at least one of
its \(2m\) original ordered marks. Marks can repeat, and several retained
components can be disjoint. For the prescribed critical nearest-neighbor
Ising model on \(\mathbb Z^3\), this complete marked record admits the
same kind of source-uniform free-box localization as the earlier
two-mark record:

\[
 \mathsf Q^{(m)}_{c,w}(C\not\subset D_R)
 \le \min\{1,C_mN/(R-N)\},
 \qquad 0\ne w\ge0,\quad \operatorname{supp}w\subset\Lambda_N,
 \quad R\ge2N.
\]

The substantial new step is a finite reflected-ghost argument that
bounds the union of **all** marked odd components by the inherited
two-point screen. It uses a positive coefficient layer of two actual
vacuum currents, with all normalizers retained. The exact deletion
identity then follows from the already credited even-partition insertion
inequality, whose proof does not require the retained set to be
connected. ES and HF subsequently give the corresponding simultaneously
growing free boxes at supercritical coupling. These are consequences for
actual source-weighted experiments; they do not assert monotonicity of
source-conditioned current laws.

The original fixed-power non-Gaussian conformal-limit problem remains
open. In particular, no positive Binder-defect estimate is obtained here.

## 1. The finite experiment and the exact union-record factorization

Let \(H\) be a finite zero-field Ising graph with finite nonnegative
couplings \(J_e\). Let \(w\ge0\) be nonzero on its vertices, put
\(M_w=\sum_xw_x\sigma_x\), and write

\[
 V_H(w)=E_HM_w^2,\qquad Q_{H,m}(w)=E_HM_w^{2m}.
\]

Draw the \(2m\) ordered marks with their actual source probabilities

\[
 \pi_{H,w}^{(m)}(\boldsymbol x)
 =\frac{\big(\prod_{i=1}^{2m}w_{x_i}\big)
               E_H\prod_{i=1}^{2m}\sigma_{x_i}}
              {Q_{H,m}(w)},\qquad
 A(\boldsymbol x)=\mathop{\triangle}_{i=1}^{2m}\{x_i\}.
 \tag{EN1}
\]

Zero-weight choices are omitted. Conditional on the marks, sample one
original integer current \(n\) with boundary \(A(\boldsymbol x)\),
and put \(\eta_e=n_e\bmod2\). Its parity law has the original
\(t_e=\tanh J_e\) weights. The output is

\[
 r=(\boldsymbol x,C,\xi),\qquad
 C=\bigcup_{i=1}^{2m}C_\eta(x_i),\qquad
 \xi=\eta\cap E(C).
 \tag{EN2}
\]

The graph on \(C\) with occupied edges \(\xi\) can have several
components, but each of them contains a mark. Marked singletons and marks
whose repeated occurrences cancel in \(A(\boldsymbol x)\) are retained.
Every edge crossing \(C\) is absent from \(\eta\), and the outside
parity graph has empty boundary. Write
\(\widehat{\mathsf Q}^{(m)}_{H,w}\) for the joint law of the marks and
the entire parity graph, and \(\mathsf Q^{(m)}_{H,w}\) for its EN2 image.

For an induced vertex set \(U\), let
\(Z_{\rm ev}(U)=\sum_{\partial\eta=\varnothing}t^\eta\).
This is the even-parity partition function. The current partition is
\(z_0(U)=Z_{\rm ev}(U)\prod_{e\in E(U)}\cosh J_e\); these two
partitions will not be interchanged. For every legal complete record,
the exact parity factorization is

\[
 \boxed{
 \mathsf Q^{(m)}_{H,w}(r)
 =\frac{\big(\prod_iw_{x_i}\big)t^\xi
                   Z_{\rm ev}(H\setminus C)}
              {Z_{\rm ev}(H)Q_{H,m}(w)}.}
 \tag{EN3}
\]

Indeed the source correlator in EN1 cancels the conditional source-parity
partition function. The remaining unrestricted outside graph is even,
because all marks are in \(C\). Its sum gives the numerator in EN3.
There is no factorial in this formula: the marks are ordered. The formula
allows arbitrary unmarked even components outside \(C\).

Let \(D\subset H\) be induced, and suppose \(w_D=w\mathbf1_D\ne0\).
The coefficients outside \(D\) need not vanish. The P331 insertion
identity, valid for an arbitrary vertex set \(U\) and \(v\notin U\), is

\[
 \frac{Z_{\rm ev}(U\cup\{v\})}{Z_{\rm ev}(U)}
 =\sum_{\substack{F\subset E(v,U)\\|F|\ {\rm even}}}
       t^F\langle\sigma_{\partial_UF}\rangle_{U,0}.
\]

Enlarging \(U\) increases every old term by GKS and adds nonnegative
terms. Iterating the increasing insertion ratios gives, for every
\(C\subset D\), connected or not,

\[
 \frac{Z_{\rm ev}(H\setminus C)}{Z_{\rm ev}(H)}
 \le \frac{Z_{\rm ev}(D\setminus C)}{Z_{\rm ev}(D)}.
\]

GKS and the nonnegative expansion in source coefficients also give
\(Q_{D,m}(w_D)\le Q_{H,m}(w)\). Thus EN3 implies recordwise

\[
 \mathsf Q^{(m)}_{H,w}(r)
 \le \frac{Q_{D,m}(w_D)}{Q_{H,m}(w)}
               \mathsf Q^{(m)}_{D,w_D}(r)
 \le \mathsf Q^{(m)}_{D,w_D}(r),\qquad C\subset D.
 \tag{EN4}
\]

Embed both laws in the common space of complete marked records. The free
\(D\) law gives zero mass to exiting records, and EN4 gives the opposite
sign of the difference on every inside record. Hence, with
\(\|P-Q\|_{\rm TV}=\sup_A|P(A)-Q(A)|\),

\[
 \boxed{
 \begin{split}
 \|\mathsf Q^{(m)}_{H,w}-\mathsf Q^{(m)}_{D,w_D}\|_{\rm TV}
 &=\mathsf Q^{(m)}_{H,w}(C\not\subset D),\\
 0\le1-\frac{Q_{D,m}(w_D)}{Q_{H,m}(w)}
 &\le\mathsf Q^{(m)}_{H,w}(C\not\subset D).
 \end{split}}
 \tag{EN5}
\]

The stronger first inequality of EN4 proves the second line by summing
over inside records. Outside source mass is included: an outside mark
itself forces exit. No conditioning removes that source mass or its
contribution to \(Q_{H,m}(w)\).

## 2. A reflected-ghost screen for all marked components

### 2.1 The finite graph and its exact auxiliary spin functions

Consider a finite reflection-symmetric ferromagnetic graph
\(H=A\sqcup B\sqcup\theta A\), where \(\theta\) fixes \(B\)
pointwise and there are no edges from \(A\) to \(\theta A\). Let the
nonzero source \(w\ge0\) be supported in \(A\), and set

\[
 M=\sum_{x\in A}w_x\sigma_x,\qquad
 M_\theta=\sum_{x\in A}w_x\sigma_{\theta x},\qquad
 V=E_HM^2=E_HM_\theta^2>0,\qquad
 C_\theta=E_HMM_\theta\in[0,V].
 \tag{EN6}
\]

Reflection gives the equality of the variances, GKS gives nonnegativity
of \(C_\theta\), and covariance Cauchy--Schwarz gives its upper bound.

For a positive finite \(h\), add a ghost \(g\) on the \(A\) side
and its reflected vertex \(\theta g\) on the other side. Join \(g\)
to \(x\) with coupling \(hw_x\), and \(\theta g\) to \(\theta x\)
with the same coupling. These are auxiliary edges used only in this
finite proof. The augmented graph still satisfies exactly the hypotheses
of the finite reflected-current screen; in particular there is no new
edge across the two open halves.

Use the normalized spin/current partition
\(z_0(J)=2^{-|V(H)|}\sum_\sigma e^{\sum J_e\sigma_e}
=\sum_{\partial n=\varnothing}\omega_J(n)\).
Summing the two ghost spins, including their factors \(1/2\), gives

\[
 Z_h:=\frac{z_0(H_h)}{z_0(H)}
       =E_H[\cosh(hM)\cosh(hM_\theta)],\qquad
 N_h:=E_H[\sinh(hM)\sinh(hM_\theta)],
\]

\[
 G_{H_h}(g,\theta g)=N_h/Z_h.
 \tag{EN7}
\]

In particular there is no missing factor of two or four from adding the
ghost vertices. Both even-series expansions have nonnegative spin
coefficients. Apply the repeated-label Ising Wick bound term by term and
compare with a centered Gaussian pair with covariance matrix
\(\left(\begin{smallmatrix}V&C_\theta\\C_\theta&V\end{smallmatrix}\right)\).
The finite spin sums and the Gaussian exponential moments ensure absolute
convergence. The Gaussian formulas give

\[
 1\le Z_h\le e^{h^2V}\cosh(h^2C_\theta)
                     \le e^{2h^2V},
\]

\[
 0\le N_h\le e^{h^2V}\sinh(h^2C_\theta)
                     \le h^2C_\theta e^{2h^2V}.
 \tag{EN8}
\]

The last inequality uses \(\sinh u\le ue^u\) for \(u\ge0\).

### 2.2 What the inherited screen actually bounds

P331 (14) says that on such a reflected finite graph,
\(H_{xy}(B)\le2G(x,\theta y)\). Here \(H_{xy}(B)\) is the
**unnormalized** hit mass for the positive support of one current sourced
at \(\{x\}\triangle\{y\}\) plus an independent vacuum current;
its normalized probability is \(H_{xy}(B)/G(x,y)\). It is not a
screen for a conditional odd-edge law. Repeated labels remain marked in
this finite statement.

Apply precisely that theorem on \(H_h\) with the coincident labels
\((g,g)\). The source set is empty, \(G(g,g)=1\), and the two currents
are independent actual vacuum currents on the augmented graph. Therefore

\[
 \mathbb P_{H_h}^{\varnothing,\varnothing}
   \big(g\longleftrightarrow B
          \text{ in the positive support of }n_1+n_2\big)
 \le 2G_{H_h}(g,\theta g)=2N_h/Z_h.
 \tag{EN9}
\]

The proof of P331 (14) permits arbitrary finite ferromagnetic couplings
on a graph with the indicated decomposition. It does not require the
ghost edges to be nearest-neighbor lattice edges. Only the subsequent
application to the original graph is a nearest-neighbor Ising statement.

### 2.3 Select one positive current layer, including repeated marks

In the nonnegative current expansion of the probability on the left of
EN9, retain only the following layer: in \(n_1\), the sum of counts
on edges from \(g\) is exactly \(2m\), all counts from \(\theta g\)
are zero, and in \(n_2\), all ghost-edge counts are zero.

Write \(k_x=n_1(gx)\). Then \(\sum_xk_x=2m\), and the boundary of
the original part of \(n_1\) is the parity set of these multiplicities.
The expansion into ordered marks has the exact multinomial factor

\[
 \prod_x\frac{(hw_x)^{k_x}}{k_x!}
 =\frac{h^{2m}}{(2m)!}
   \sum_{\boldsymbol x:\,k(\boldsymbol x)=k}
          \prod_{i=1}^{2m}w_{x_i}.
\]

Here \(k(\boldsymbol x)_x=\#\{i:x_i=x\}\).

Every vertex that occurs as a mark has a **positive** count on its edge
to \(g\), even when its multiplicity is a positive even number. Thus if
any marked odd component of the original part of \(n_1\) reaches \(B\),
that odd path together with its positive ghost edge connects \(g\) to
\(B\) in the positive support of \(n_1+n_2\). Replacing that auxiliary
positive support by its odd-edge support would lose this implication for
repeated marks and is not done.

Let
\(p_m(B)=\mathsf Q^{(m)}_{H,w}(C\cap B\ne\varnothing)\), with the
original source experiment EN1--2 and \(Q_m=E_HM^{2m}\).
Summing the original sourced current and the independent original vacuum
current inside this selected layer gives exactly

\[
 \mathbb P_{H_h}^{\varnothing,\varnothing}
  (\text{selected layer and an original marked odd component hits }B)
 =\left(\frac{z_0(H)}{z_0(H_h)}\right)^2
        \frac{h^{2m}Q_m}{(2m)!}\,p_m(B)
 =Z_h^{-2}\frac{h^{2m}Q_m}{(2m)!}\,p_m(B).
 \tag{EN10}
\]

To check the source normalization directly, the original joint mass of
an ordered tuple and a sourced current is
\((\prod_iw_{x_i})\omega_J(n_1)/(z_0(H)Q_m)\); this follows by
cancelling the actual correlator in EN1. The extra original vacuum
current sums to \(z_0(H)\). These are the two base partitions in EN10.
The selected layer need not have mass one, and no renormalized conditional
law is inserted into EN9.

All unselected current terms are nonnegative. EN9--10 therefore imply

\[
 p_m(B)\le
 \frac{2(2m)!Z_hN_h}{h^{2m}Q_m}.
\]

Jensen applied to \(M^2\) gives \(Q_m\ge V^m\). Choose the single
positive value \(h=V^{-1/2}\). Then EN8 gives \(Z_h\le e^2\),
\(N_h\le e^2C_\theta/V\), and \(h^{2m}Q_m\ge1\). Hence the finite
all-marked-component screen is

\[
 \boxed{
 p_m(B)\le \min\{1,A_m C_\theta/V\},
 \qquad A_m=2e^4(2m)!.}
 \tag{EN11}
\]

This argument extracts a nonnegative current layer and evaluates an
inequality at one positive \(h\). It does not differentiate an inequality
between normalized probabilities to compare coefficients. It does not
condition the original source law on a boundary configuration. The
factorial constant is left unoptimized; \(m\) is fixed throughout.

## 3. Critical cubic localization and the order of volume limits

Return to the prescribed zero-field, free critical nearest-neighbor
Ising state \(\mu_c\) on \(\mathbb Z^3\). Set
\(\Lambda_N=\{|x|_\infty\le N\}\) and
\(D_R=\{|x|_\infty<R\}\). Initially \(R\ge2N\ge2\) are
integers and \(w\ge0\), \(w\ne0\), is supported in \(\Lambda_N\).

First use the same even torus \((\mathbb Z/(2T\mathbb Z))^3\),
\(T>4R\), for each of the six face reflections
\(\theta_{i,s}(x)_i=2s-x_i\), \(s=\pm R\). The fixed set has both
planes \(x_i=s\) and \(x_i=s+T\); the two complementary slabs have no
direct edge between them, and all source vertices lie in one slab. Add
the auxiliary reflected ghost pair separately for each application of
EN11 to this same base torus. Its values of \(V_T=E_TM_w^2\) and
\(Q_{T,m}=E_TM_w^{2m}\) are the actual original torus moments.

An original marked odd component exiting \(D_R\) reaches at least one
near face. That event is included in hitting the corresponding full fixed
set, including the companion plane. The union bound and EN11 give

\[
 \mathsf Q^{(m)}_{T,w}(C\not\subset D_R)
 \le \frac{A_m}{V_T}
       \sum_{i=1}^3\sum_{s=\pm R}
          \sum_{a,b}w_aw_bG_T(a,\theta_{i,s}b).
 \tag{EN12}
\]

No independently centered free box is substituted for the torus in this
reflection calculation.

### Local convergence before component convergence

At fixed \(N,R,w\), critical uniqueness at the scope credited in P331
identifies every local torus spin limit and the free-box spin limit with
\(\mu_c\). For any fixed finite edge set \(F\), parity pattern
\(\zeta\subset F\), and fixed ordered tuple, the finite identity
generalizing P331 (16) is

\[
 \begin{split}
 &\widehat{\mathsf Q}^{(m)}_{H,w}
      (\boldsymbol x,\eta|_F=\zeta)\\
 &\quad=\frac{\prod_iw_{x_i}}{Q_{H,m}(w)}
       t^\zeta\prod_{e\in F}\cosh J_e\,
       E_H\left[
        \sigma_{A(\boldsymbol x)\triangle\partial\zeta}
                     e^{-\sum_{e\in F}J_e\sigma_e}\right].
 \end{split}
 \tag{EN13}
\]

Deleting \(F\) in the residual parity partition proves the formula.
Its right side depends on finitely many spins. For compactly supported
\(w\), \(Q_{H,m}(w)\) also converges by local spin convergence and is
bounded below by \((\sum_xw_x^2)^m>0\). The finitely many tuple choices
and EN13 therefore define the unique limiting marked parity law. This is
also the parity image of the original current construction in ES, by the
same finite formula.

For fixed \(N,R\), the all-marked exit event is a finite cylinder:
some mark has an odd path with a first hit on a face, witnessed entirely
using edges of \(\Lambda_R\). This statement is valid even when the
whole eventual component might be infinite. Thus EN12 passes to the
limiting law as \(T\to\infty\) **before** varying \(N\), \(R\), or
\(w\). Write \(W=\sum_xw_x\), \(V=\mu_cM_w^2\), and
\(g(s)=G_c(0,se_1)\). The credited MMS bound gives

\[
 e^{(m)}_{c,w}(R):=\mathsf Q^{(m)}_{c,w}(C\not\subset D_R)
 \le \min\{1,6A_mW^2g(2(R-N))/V\}.
 \tag{EN14}
\]

### A source-uniform estimate without choosing an exponent

Let \(\chi_r=\sum_{x\in\Lambda_r}G_c(0,x)\). P331 (18)--(20),
using the sliding estimate credited there to ADC Theorem 5.6, give a fixed
\(K\ge1\) such that

\[
 \chi_s\le K(s/r)^2\chi_r\quad(s\ge r\ge1),\qquad
 V\ge\frac{W^2\chi_N}{2000KN^3},\qquad
 g(s)\le\frac{27K\chi_N}{sN^2}\quad(s\ge N).
 \tag{EN15}
\]

For the middle inequality, one can explicitly take
\(T_N=\sum_{z\in\Lambda_{2N}}\sigma_z\): positivity gives
\(\operatorname{Cov}(M_w,T_N)\ge W\chi_N\), while sliding gives
\(\operatorname{Var}T_N\le2000KN^3\chi_N\); Cauchy--Schwarz then
proves it for every nonnegative source, without a diffuse-weight
hypothesis. The final inequality is MMS plus sliding as in P331.

Substitute \(s=2(R-N)\) into EN14--15. For integer scales one may use
\(C_m=162000A_mK^2\), giving

\[
 \boxed{
 e^{(m)}_{c,w}(R)\le\rho_m(N,R)
 :=\min\{1,C_mN/(R-N)\}.}
 \tag{EN16}
\]

For fixed source support let \(R\to\infty\) only now. EN16 proves
that the union of all marked odd components is finite almost surely.
This finiteness was not assumed in the cylinder limit.

Next pass EN4 through a common free outer exhaustion. Each fixed complete
record is a finite cylinder, including absence of every odd edge crossing
its vertex set. For any fixed finite \(D\), there are only finitely
many records lying in \(D\). The now established probability law is
supported on a countable collection of finite records. Hence EN4--5 pass
to the critical law, even if the compact source has mass outside \(D\).
In particular, when \(w_D\ne0\),

\[
 \boxed{
 \begin{split}
 \|\mathsf Q^{(m)}_{c,w}-\mathsf Q^{(m),\mathrm f}_{D,w_D}\|_{\rm TV}
 &=e^{(m)}_{c,w}(D),\\
 0\le1-\frac{E^{\mathrm f}_{D,\beta_c}M_{w_D}^{2m}}
                    {\mu_cM_w^{2m}}
 &\le e^{(m)}_{c,w}(D).
 \end{split}}
 \tag{EN17}
\]

Here \(e^{(m)}_{c,w}(D)=\mathsf Q^{(m)}_{c,w}(C\not\subset D)\).
The finite-domain law is its genuine free native experiment with its own
\(2m\)-th source moment. The conclusion concerns the complete marked
union record, not the entire unmarked parity graph in the outer volume.

The uniform consequence of EN16 is

\[
 \boxed{
 \lim_{L\to\infty}\sup_{N\ge1}
 \sup_{\substack{0\ne w\ge0\\\operatorname{supp}w\subset\Lambda_N}}
 \|\mathsf Q^{(m)}_{c,w}
           -\mathsf Q^{(m),\mathrm f}_{D_{\lceil LN\rceil},w}\|_{\rm TV}
 =0.}
 \tag{EN18}
\]

For every fixed \(L\), the bound is of order \(C_m/(L-1)\); it does
not disappear merely by sending \(N\to\infty\). The integer proof
extends to all sufficiently large real scales by rounding and increasing
the fixed constant. For example, when \(R\ge4N\), replace the source
radius by \(\lceil N\rceil\) and the domain radius by \(\lceil R\rceil\);
their margins are comparable. For the remaining bounded ratios the
trivial bound one suffices after increasing \(C_m\). The uniformity in
EN18 comes from EN15, not an exchange of independent volume limits.

## 4. Full sources and their actual even-moment mark tails

At a fixed scale let \(0\ne w\in\ell^1\), \(w\ge0\), and let
\(B\) be finite with \(w^B=w\mathbf1_B\ne0\). The current/parity
construction with a summable source is the original countable mixture
EN1. Conditioning all \(2m\) ordered marks to lie in \(B\) gives
exactly the same experiment with source \(w^B\), with conditioning
probability \(Q_m(w^B)/Q_m(w)\). Thus

\[
 \|\mathsf Q^{(m)}_{c,w}-\mathsf Q^{(m)}_{c,w^B}\|_{\rm TV}
 =1-\frac{Q_m(w^B)}{Q_m(w)}\longrightarrow0,
 \qquad B\uparrow\mathbb Z^3.
 \tag{EN19}
\]

The equality remains true after retaining EN2 because its ordered marks
still identify the conditioning event. Moment convergence follows either
from the nonnegative source expansion or from uniform convergence of the
summable spin sums. Each conditional compact-source law has finite
marked components, so the full-source law does too. Passing EN17 from
\(w^B\) to \(w\), with \(B\) containing the fixed domain \(D\),
proves EN17 for every summable nonnegative source. This is a source-tail
limit at fixed physical parameters; it precedes any scale schedule.

For a quantitative tail bound no higher-cumulant monotonicity is needed.
If \(0\le v\le w\), compare the positive source coefficients of
\(Q_m(w)-Q_m(v)\) and apply the repeated-label Wick inequality to each
even spin product. Writing \(V(w)=\mu_cM_w^2\), this gives

\[
 \begin{split}
 0\le Q_m(w)-Q_m(v)
 &\le (2m-1)!!\,[V(w)^m-V(v)^m]\\
 &\le m(2m-1)!!\,[V(w)-V(v)]V(w)^{m-1}.
 \end{split}
\]

\[
 \boxed{
 1-\frac{Q_m(v)}{Q_m(w)}
 \le m(2m-1)!!\left(1-\frac{V(v)}{V(w)}\right).}
 \tag{EN20}
\]

The denominator is paid by \(Q_m(w)\ge V(w)^m\). This is only a
comparison of source coefficients within one spin law, not a statement
that a high connected cumulant is coupling-monotone.

For a fixed nonzero nonnegative Schwartz function \(r\), let
\(w_N(x)=r(x/N)\) and \(w_N^M=w_N\mathbf1_{\Lambda_{MN}}\).
HF13--14 prove, for every fixed \(q>0\), uniformly at sufficiently
large real \(N\),

\[
 V_c(w_N)\asymp_r N^3\chi_{\lfloor N\rfloor},\qquad
 0\le1-\frac{V_c(w_N^M)}{V_c(w_N)}\le C_{r,q}M^{-q}.
 \tag{EN21}
\]

These estimates use the actual full-source variance. For reference, the
upper and tail bounds partition the lattice into cubes of side
\(\lceil N\rceil\), use the sliding bound for each block variance, and
sum the rapidly decreasing block suprema by covariance Cauchy--Schwarz.
The lower bound retains a cube on which the fixed source is positive and
uses sliding at a fixed ratio. They also cover a Gaussian source.

Choose \(M\) large enough that \(w_N^M\ne0\). EN19--21 and the
compact screen give, whenever \(2MN\le R\), with rounding absorbed in
the constants,

\[
 e^{(m)}_{c,w_N}(R)
 \le C_{m,r,q}M^{-q}
          +\min\{1,C_mMN/(R-MN)\}.
\]

\[
 \boxed{
 e^{(m)}_{c,w_N}(R)\le C_{m,r}(R/N)^{-1/2}}
 \quad\text{for all sufficiently large }N,R/N.
 \tag{EN22}
\]

The second line takes \(M=\sqrt{R/N}\) and \(q=1\). The reference
source is the full \(w_N\), while the genuine free-box experiment uses
\(w_N\mathbf1_{D_R}\) and its own moment normalizer. No tail or rare
mark conditioning is discarded. There is no uniform spatial-tail claim
for arbitrary scale-dependent summable sources.

## 5. The actual upper-coupling free boxes supplied by ES and HF

This section uses the already proved ES and HF results at their declared
critical-energy ancestry. Sections 1--4 did not require LHC, GLH, energy
collapse or a tangent classification.

For \(\delta\ge0\), let \(E_R^{\rm int}\) count every nearest-neighbor
internal edge of \(D_R\) once, and define

\[
 d\mu_{R,\delta}^{\rm loc}
 =\frac{e^{\delta E_R^{\rm int}}}
        {\mu_c e^{\delta E_R^{\rm int}}}\,d\mu_c,
 \qquad
 \nu_{R,\delta}=\mu^{\rm f}_{D_R,\beta_c+\delta}.
\]

The first law changes finitely many couplings of the infinite critical
model; all crossing and exterior couplings remain \(\beta_c\). The
second is a genuine finite homogeneous free box. The coupling
\(\beta_c+\delta\) is supercritical for \(\delta>0\), on the ordered
side, and corresponds to lower physical temperature.

Write

\[
 \epsilon_{R,\delta}
 =\sqrt{\chi^2(\mu_{R,\delta}^{\rm loc}\Vert\mu_c)},\qquad
 \alpha^{(m)}_{R,\delta}
 =\sup_{0\ne w\in\ell^1,\,w\ge0}
    \|\mathscr P^{(m,1)}_{R,\delta,w}
                 -\mathscr P^{(m,1)}_{c,w}\|_{\rm TV}.
 \tag{EN23}
\]

Here \(\mathscr P^{(m,1)}\) is ES's complete original integer-current
law, with EN1's ordered mark prior and one current. Its record map is
exactly EN2, independent of the values of the couplings.

For every fixed \(R,\delta,w\), ES's finite local, strictly positive
current density identifies the infinite locally perturbed law and makes
it mutually absolutely continuous with the critical marked current law.
Thus its full marked odd-component union is finite almost surely. Pass
EN4--5 through common free outer boxes with these same fixed local
couplings, using the finite-cylinder formula or ES's local current
construction. For full summable sources, first perform this passage at a
fixed finite source truncation, then restore the source by its exact
\(2m\)-th moment mark tail. None of these passages takes the outer-box
radius and the thermal schedule to infinity together.

The exact deletion identity consequently compares the locally perturbed
native law with \(\nu_{R,\delta}\), including any source mass outside
\(D_R\). Data processing of EN23 first bounds its difference from the
critical native law, and also bounds the change of the exit event.
For \(w\mathbf1_{D_R}\ne0\), the triangle inequality gives

\[
 \boxed{
 \|\mathsf Q^{(m),\mathrm f}_{R,\delta,w\mathbf1_{D_R}}
                   -\mathsf Q^{(m)}_{c,w}\|_{\rm TV}
 \le e^{(m)}_{c,w}(R)+2\alpha^{(m)}_{R,\delta}.}
 \tag{EN24}
\]

In particular no reflected screen is applied to the inhomogeneous
locally perturbed law. The only critical boundary error is the explicitly
paid one in EN16 or EN22.

There is also the correctly normalized moment comparison. Ordinary GKS,
source positivity, and ES7 give

\[
 E^{\rm f}_{D_R,\beta_c}M_{w\mathbf1_{D_R}}^{2m}
 \le E_{\nu_{R,\delta}}M_{w\mathbf1_{D_R}}^{2m}
 \le E_{\mu_{R,\delta}^{\rm loc}}M_w^{2m}
 \le [1+K_m\epsilon_{R,\delta}]\,\mu_cM_w^{2m},
\]

where \(K_m=\sqrt{(4m-1)!!-1}\). The left endpoint and EN17 yield

\[
 \boxed{
 1-e^{(m)}_{c,w}(R)
 \le\frac{E_{\nu_{R,\delta}}M_{w\mathbf1_{D_R}}^{2m}}
               {\mu_cM_w^{2m}}
 \le1+K_m\epsilon_{R,\delta}.}
 \tag{EN25}
\]

The lower endpoint is the critical **free-box** moment. There is no
assertion that the full infinite critical correlation is bounded above
by its counterpart in the warm free box. No lower source-potential bound
near the finite boundary is needed.

### One simultaneous schedule, at the box scale

Use exactly the GLH function \(h(R)\to\infty\),
\(h(R)=O(\log\log R)\), chosen in HF for the internal-edge profile.
The inherited likelihood result and ES10 give, for each fixed \(m\),

\[
 \delta_RR^2=o(h(R))
 \quad\Longrightarrow\quad
 \epsilon_{R,\delta_R}\to0,\qquad
 \alpha^{(m)}_{R,\delta_R}\to0.
 \tag{EN26}
\]

The full integer count correction is paid in ES by
\(\sum_e|d_e^{[p]}-pd_e|=O((\delta_RR^2)^2/R)\to0\),
in addition to the source normalizer bound. It is not omitted merely
because the spin likelihood is small.

For all sufficiently large real \(N\), set

\[
 H(N)=\inf_{r\ge N}h(r),\qquad
 u_N=\max\{1,s_N\}=o(H(N)),\qquad s_N\ge0,
\]

\[
 \boxed{
 \delta_N=s_N/N^2,\qquad
 L_N=(H(N)/u_N)^{1/4},\qquad
 R_N=\lceil NL_N\rceil.}
 \tag{EN27}
\]

The function \(H(N)\) is positive eventually and diverges; no monotonicity
of the original energy variance is assumed. HF23 gives explicitly

\[
 R_N/N\to\infty,\qquad
 \frac{\delta_NR_N^2}{h(R_N)}
 \le4\sqrt{u_N/H(N)}\longrightarrow0.
\]

Thus EN26 is used at scale \(R_N\) with strength
\(\delta_NR_N^2\). For every fixed \(m\), EN16, EN22 and EN24--25
now imply

\[
 \boxed{
 \begin{split}
 \|\mathsf Q^{(m),\mathrm f}_{R_N,\delta_N,w_N\mathbf1_{D_{R_N}}}
                -\mathsf Q^{(m)}_{c,w_N}\|_{\rm TV}&\longrightarrow0,\\
 \frac{E_{\nu_{R_N,\delta_N}}
                   M_{w_N\mathbf1_{D_{R_N}}}^{2m}}
                {\mu_cM_{w_N}^{2m}}&\longrightarrow1.
 \end{split}}
 \tag{EN28}
\]

The conclusions are uniform over arbitrary nonzero nonnegative
\(w_N\) supported in \(\Lambda_N\). They also hold for every fixed
nonzero nonnegative Schwartz profile \(w_N(x)=r(x/N)\), including its
full source tail. In the latter case the boundary error is
\(O_{m,r}(L_N^{-1/2})\); in the compact case it is
\(O_m((L_N-1)^{-1})\).

For example, \(s_N=\sqrt{H(N)}\) has
\(\delta_NN^2\to\infty\), \(R_N/N\asymp H(N)^{1/8}\), and
\(\delta_NR_N^2=O(H(N)^{3/4})=o(h(R_N))\). This is the existing
HF schedule applied to the newly localized complete even-mark native
record. The claim is for each fixed \(m\); its factorial constants do
not supply a regime of growing numbers of source marks.

## 6. What was added, and the exact remaining boundary

The new finite step is EN7--11: the reflected positive ghost layer
converts an exit of any original marked odd component into a legitimate
two-point positive double-current hit event. The outside-source,
disconnected-union deletion calculation EN3--5 then combines it with the
critical lattice bounds to prove EN16--18 for the actual model. The full
source moment tail EN19--22 preserves the natural mark prior. ES and HF
are used, with their own paid hypotheses, only for EN23--28.

The resulting complete-record approximation transports every event of
these fixed-even-mark native unions in absolute TV. It does not remove
the cost of conditioning on an event of vanishing probability. It does
not give a source-uniform theorem for arbitrary deterministic even
source sets after discarding their correlation denominators. On its own, this odd-record theorem does not
localize the complete positive support of a sourced-plus-vacuum current
pair, the unmarked vacuum components, or the actual LNR inverse-loss
observable. The [separate PC theorem](even-source-positive-current-localization.md)
proves the positive marked-component statement with its own integer-count proof. The positive auxiliary graph is a tool for an upper bound;
it has not replaced the original parity record.

No infinite homogeneous supercritical law appears in EN24--28. None of
the arguments establishes a positive critical fourth defect, divergence
of \(t\chi(\beta_c-t)\) on every residue branch, a fixed pure-power
normalization, uniqueness of the scaling law, or full conformal covariance.

## 7. Direct sources, formation, and review scope

1. **P331**, [Uniform free-box localization of the native marked
   component](https://github.com/TheorySwampland/ising-model/blob/36dd5e1c01205d9a62dc71c9704ccd316e4aabaa/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/native-component-finite-volume-localization.md),
   Git blob `7884d5518d30a644b4882b25fff05251cf61dc5a`. The complete body was
   read. The precise reused inputs are its arbitrary-set insertion proof
   (3)--(5), the finite reflected screen and its reconstructed proof
   (10)--(14), its torus/cylinder and critical uniqueness passage, and
   the critical MMS/sliding/positive-cone bounds (18)--(20). Its original
   two-mark localization is credited rather than claimed here. Its
   historical self-review label is not an independent review of this
   manuscript or a substitute for examining the finite screen.

2. **ES**, `intake/current_transport/finite-even-source-current-transport.md`,
   complete formation text read, 15,118 bytes, Git blob
   `29032f0491199380a061afe195d22b9cfdaed1c3`, SHA-256
   `e383fed68fd7dd82564370d089f5f2c00423b8844bc668663547e3196dbdd95d`.
   Its current construction, complete likelihood, source normalization
   ES4--12 and deterministic-source limitations are retained. The
   [published canonical text](https://github.com/TheorySwampland/ising-model/blob/b8d8c151e590a1c3018ea217333c9f3cdd2aa398/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/finite-even-source-current-transport.md),
   Git blob `992f81502feba8c91c9e642022a59df8ee69cdd4`, was also read in
   full at that actual commit, including its one-direction rare-event
   conditioning clarification. The finite reflection proof EN6--11 does
   not depend on ES.

3. **HF**, accepted formation v4
   `intake/thermal_frontier/growing-heated-free-box-window.md`, 26,364
   bytes, Git blob `3caf61f1e374ea956efec9cc6ef79b2ef3e3f745`, SHA-256
   `ad75430eb0d02470f0680998bf2c7d62c4ad8b131f7c96042e37463a67369a68`.
   Its whole independent review was read and accepted separately. The
   direct uses here are its full Schwartz source estimates HF13--16,
   local-to-genuine-free-box strategy, and the synchronized schedule
   HF21--23. That existing review does not certify this new ghost proof.
   The [published canonical text](https://github.com/TheorySwampland/ising-model/blob/389f475becfdae45a11832189797d917a81ed517/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/growing-upper-coupling-free-box-window.md),
   Git blob `4b5d8b43f4bfac1e6010df8b04f6fe68e7f70ddf`, was read in full;
   it updates the adoption header and review link while retaining HF1--28.

4. **CT**, [Complete current transport under local energy
   perturbations](https://github.com/TheorySwampland/ising-model/blob/b8d8c151e590a1c3018ea217333c9f3cdd2aa398/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/local-energy-full-current-transport.md),
   Git blob `c252a8239deac0b5e09db56168f59de612138ab6`; **LHC**,
   [Local energy heating continuation](https://github.com/TheorySwampland/ising-model/blob/4af10b00ac22092d1e9f75960ca2123916ded156/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/local-energy-heating-continuation.md);
   and **GLH**, [Growing local energy heating
   window](https://github.com/TheorySwampland/ising-model/blob/80f8b2a6910cee83768b037f71f87714a4e875ee/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/growing-local-energy-heating-window.md).
   Their complete direct mathematical bodies were read during HF
   formation. Their substantial critical energy-collapse ancestry is
   adopted at its stated boundary, not independently recertified by the
   present extension.

All units are used according to their stated hypotheses and proofs. Root's
formation checks of EN7--11 are acknowledged above. The complete independent
review linked above covers this actual proof and is accepted at its stated
source boundary; no predecessor PASS label supplies that review.
