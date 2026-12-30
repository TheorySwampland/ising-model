# Actual vacuum parity, mixed interfaces and original-history count windows

**Unit:** Ising 3.3.8.
**Mathematical authors:** /root/remote_intake and /root/linear_response.
**Status:** joint author manuscript; complete nonauthor review pending.
The original non-Gaussian conformal-limit problem remains OPEN.

This batch relates three existing quantities without changing their laws:
the mixed-vertex interface of the actual queried set, the parity boundary
of an independent original vacuum HT pattern on that set, and the full
fresh-lower-FK matching certificate. It proves conditional count bounds,
original-prior lower-tail estimates, a necessary history-interface window,
and a completed-entropy finiteness comparison. It proves no positive
matching mean or outside-response mass.

The count below is not the length of an exploration, the number of
effective observations, or a physical distance. Its relation to the
original source displacement is proved explicitly.

## 1. The original laws and the exact interface

Work in the original free nearest-neighbor Ising state on E, the edges
of Z^3, at the same finite positive beta_c. Put

\[
 t=\tanh\beta_c,\qquad
 \theta=\frac{t^4}{1+t^4}\in(0,1/2),\qquad
 a=\frac{\theta}{54},\qquad
 \gamma=\frac{\theta(1-\log2)}{54}>0 .
 \tag{VI1}
\]

For a finite edge set K, retain all vertices in H=E minus K. Define
exactly the interface used in IE30,

\[
 \mathcal B(K)=\{v:0<\deg_K(v)<6\},\qquad b(K)=|\mathcal B(K)|.
 \tag{VI2}
\]

It is not one of the cavity vertex sets in AG/BH. All cardinalities
in VI2 are finite; no assumption that K is small is made.

Let eta^0 be an additional original vacuum HT configuration, with
the canonical free-box law established in PM36. It is independent of
the completed source history. Put B=eta^0 intersect K, A=partial B,
and k=|A|, where the boundary is reduced modulo two.

Under a fresh ordinary FK law phi_H, let I_A be the event that every
cluster has even A parity and g_A^H=phi_H I_A. The adopted exact
PM36 marginal is

\[
 Z_K=\sum_{B\subseteq K}t^{|B|}g_{\partial B}^H\ge1,\qquad
 q_K(B)=\frac{t^{|B|}g_{\partial B}^H}{Z_K}.
 \tag{VI3}
\]

Thus q_K is the actual law of the additional vacuum restriction.
It is not an optimized label distribution, the original history's odd
trace, a positive-current union, or a parity-trail substitute for one.
Zero-q labels need not be removed from deterministic statements.

For a nonzero nonnegative summable source w, preserve the original
completed joint prior

\[
 \nu_w(x,y,h)=
 \frac{w_xw_yG_E(x,y)}{V_E(w)}\,\pi_{x\to y}(h),\qquad
 V_E(w)=\sum_{x,y}w_xw_yG_E(x,y).
 \tag{VI4}
\]

The fixed neighbor order, every zero query, and the genuine empty
diagonal history are retained. The adopted proper-completion input
gives finite K_h almost surely. The abbreviation h below can include
its two source coordinates. The additional joint law is exactly

\[
 \mathbf Q_w(dh,dB)=\nu_w(dh)\,q_{K_h}(B).
 \tag{VI5}
\]

When a lower FK sample is needed, it is fresh phi_(E minus K_h),
independent of the additional vacuum label conditional on h.
No claim about a different HT/FK joint coupling is used.

## 2. Vacuum support and a local mixed plaquette

Every vertex of eta^0 has even degree. This holds in finite free
vacuum expansions and passes as a finite-pattern event to their
canonical limit. If deg_K(v)=0, its B degree is zero. If deg_K(v)=6,
its B degree is its full vacuum degree and is even. Therefore

\[
 \partial B\subseteq\mathcal B(K),\qquad
 0\le k\le b(K),\qquad k\ \hbox{is even}.
 \tag{VI6}
\]

For each v in mathcal B(K), choose a K incident edge and an
E minus K incident edge. If they are perpendicular, use their
unit plaquette at v. If they are collinear, take a third
perpendicular incident direction. Whichever color this third edge
has, pair it with one of the two original edges of the other color.
This is the mixed-pair geometry already proved in IE22.

Fix deterministic orders to make every choice unambiguous. The
resulting plaquette P_v has exactly one K edge among its two edges
incident to v. Toggling all four cycle edges therefore flips

\[
 Y_v=1_{\{v\in\partial(\eta^0\cap K)\}} .
 \tag{VI7}
\]

Only this parity-flip assertion, rather than a connection event or
an FK entropy comparison, is required from the plaquette.

## 3. The actual vacuum conditional kernel

### 3.1 Finite free boxes

First choose a finite free box containing K, all endpoint stars,
and the finitely many plaquettes under consideration. Vacuum edge
sets in that box have probability proportional to t^(number of edges)
subject to even degree at every vertex.

Condition on every edge outside one selected unit cycle P_v.
For any exterior assignment of positive probability, the four
parity equations on the cycle have exactly two solutions. Indeed,
after one cycle bit is chosen, the other three are successively
determined; consistency is guaranteed by the existence of the
conditioning fiber. The second solution is the complement of the
first on all four edges.

If the first solution has j edges, the two conditional weights are
t^j and t^(4-j). Both are strictly positive. VI7 says precisely one
solution has Y_v=1. Consequently

\[
 \theta\le
 \mathbf P^\varnothing(Y_v=1\mid\hbox{all edges outside }P_v)
 \le1-\theta .
 \tag{VI8}
\]

This is a vacuum cycle calculation. It does not assert independent
vacuum edges or apply an FK single-edge conditional formula.

There is a useful joint version. For finitely many vertex-disjoint
selected cycles P_1,...,P_n, condition on all edges outside their
union R. At each cycle the same two parity solutions remain.
No parity equation contains an unknown edge from two different
cycles. The weight t^(number of edges) also factors across them.
Thus their two-state choices are conditionally independent, and the
corresponding selected indicators have parameters p_i satisfying

\[
 \mathcal L((Y_{v_i})_{i=1}^n\mid\sigma(\eta^0_e:e\notin R))
   =\bigotimes_{i=1}^n\operatorname{Bernoulli}(p_i),
 \qquad \theta\le p_i\le1-\theta .
 \tag{VI9}
\]

The p_i depend on the actual exterior assignment. Neither equality
of their parameters nor unconditional independence is asserted.

### 3.2 Passage of this same conditional kernel

The free-box vacuum finite-pattern limit used in VI3 is an adopted
PM36 construction. The conditional kernels just obtained depend only
on the finitely many exterior edges incident to the cycle vertices.
For a bounded cylinder function F of edges outside R and a function
u of the bits in R, the finite-box conditional-expectation identity
has both sides depending on finitely many bits. Passing to the
canonical limit preserves it.

A monotone-class extension in F gives the identity for every bounded
function measurable with respect to all edges outside R. Exterior
patterns with incompatible local parity have probability zero;
the kernel may be assigned arbitrary values there. This proves
VI8--VI9 as conditional statements in the original infinite vacuum
law, without conditioning on an exact infinite cluster or presuming
absence of infinite clusters.

In particular, summing the single-vertex probabilities in VI8 gives

\[
 \theta b(K)\le E_{q_K}k\le(1-\theta)b(K).
 \tag{VI10}
\]

VI10 is an unconditional q_K statement. It is not claimed with
theta b on the left after an arbitrary common exterior has been
revealed; selected-cycle conditional bounds are stated next.

## 4. A separated family and full conditional count bounds

Color Z^3 by its three coordinates modulo 3. There are 27 colors.
Choose a largest color class in mathcal B(K), breaking ties
deterministically, and write its vertices as v_1,...,v_n. Then

\[
 n\ge \frac{b(K)}{27}.
 \tag{VI11}
\]

Each P_v lies in v+[-1,1]^3. Two distinct same-color centers differ
by at least 3 in some coordinate; their cycle vertex sets are
disjoint. In particular an earlier selected-center indicator is
measurable outside a later selected cycle. This also supplies a
sequential-conditional proof if one prefers not to use VI9.

Let mathscr G_K be the sigma field of all vacuum bits outside
R=union_i P_(v_i), and X=sum_i Y_(v_i). In the actual conditional
law, VI9 and k>=X prove stochastic domination

\[
 \mathcal L(k\mid\mathscr G_K)
    \succeq \operatorname{Binomial}(n,\theta).
 \tag{VI12}
\]

Here the meaning is that every bounded increasing function of k has
conditional expectation at least its binomial expectation. A proof
coupling uses independent auxiliary uniforms to generate the
Bernoulli choices with parameters p_i>=theta, and then samples the
remaining actual configuration conditional on those choices.
It preserves the vacuum marginal; it does not introduce a replacement
history law or reweight q_K.

For 0<=s<=1 and lambda>=0, with the convention s^0=1 at s=0,

\[
 \begin{split}
 E[s^k\mid\mathscr G_K]
 &\le(1-\theta+\theta s)^n
 \le\exp\!\left[-\frac{\theta b(K)}{27}(1-s)\right],\\
 E[e^{-\lambda k}\mid\mathscr G_K]
 &\le\exp\!\left[-\frac{\theta b(K)}{27}
                         (1-e^{-\lambda})\right].
 \end{split}
 \tag{VI13}
\]

These inequalities hold after averaging over any smaller exterior
sigma field and, in particular, under the actual q_K marginal.
They also cover K empty: then n=b=k=0.

Integrating the first bound before its exponential simplification
gives, again conditionally and hence unconditionally,

\[
 \begin{split}
 \frac1{b(K)+1}
 &\le E\!\left[\frac1{k+1}\,\middle|\,\mathscr G_K\right]\\
 &\le
 \frac{1-(1-\theta)^{n+1}}{\theta(n+1)}
 \le\min\left\{1,\frac{27}{\theta(b(K)+1)}\right\}.
 \end{split}
 \tag{VI14}
\]

The exact integral is a binomial bound, not an identity for k.
The last comparison uses n+1>=(b+1)/27; the bound by 1 is retained
separately.

Choosing lambda=log2 in VI13 and using VI1 yields

\[
 \mathbf P^\varnothing(k\le a b(K)\mid\mathscr G_K)
       \le e^{-\gamma b(K)},\qquad
 q_K(k=0)\le(1-\theta)^n
       \le e^{-\theta b(K)/27}.
 \tag{VI15}
\]

All thresholds are interpreted against the integer count, including
b=0. No positive boundary-count moment has been discarded.

## 5. Every fixed negative count moment

For every fixed alpha>0, the pointwise upper bound k<=b gives the
lower comparison below. Split the upper expectation on k<=ab
and k>ab and use VI15. Since 0<a<1,

\[
 \begin{split}
 (b+1)^{-\alpha}
 &\le E[(k+1)^{-\alpha}\mid\mathscr G_K]\\
 &\le (1+ab)^{-\alpha}+e^{-\gamma b}\\
 &\le C_{\alpha,\beta_c}(b+1)^{-\alpha}.
 \end{split}
 \tag{VI16}
\]

For example the following explicit finite constant suffices:

\[
 C_{\alpha,\beta_c}
 =a^{-\alpha}
   +e^\gamma\max\left\{1,
              \left(\frac{\alpha}{e\gamma}\right)^\alpha\right\}.
 \tag{VI17}
\]

Indeed (b+1)^alpha exp(-gamma b) is at most the second summand:
put z=b+1 and maximize z^alpha exp(-gamma z) for z>0.
These conditional comparisons pass unchanged to q_K and then to
any original prior over finite K.

In particular, for the unaltered joint law VI5,

\[
 \begin{split}
 \theta E_{\nu_w}b
 &\le E_{\mathbf Q_w}k
       \le(1-\theta)E_{\nu_w}b,\\
 E_{\nu_w}(b+1)^{-\alpha}
 &\le E_{\mathbf Q_w}(k+1)^{-\alpha}
       \le C_{\alpha,\beta_c}E_{\nu_w}(b+1)^{-\alpha}.
 \end{split}
 \tag{VI18}
\]

The first line uses extended nonnegative expectations; either side
may be infinite. The second line is finite without any moment
assumption because the random variables lie in [0,1].

## 6. What the original completed history forces geometrically

The exact history rule, directly recorded in SP2--SP3 and adopted
in NG5, retains a finite odd subset k_h of the entire queried set
K_h with

\[
 k_h\subseteq K_h,\qquad
 \partial k_h=\{x\}\mathbin{\triangle}\{y\}.
 \tag{VI19}
\]

Here k_h is an edge set belonging to the original source history;
it is not the new count k of an independent vacuum label. The
ordered odd trail can revisit vertices but uses no edge twice.
Zero queries remain in K_h. For x=y the prescribed history is empty.

If x!=y, the finite graph with edge set k_h has exactly x and y
as its odd-degree vertices. Every connected component has an even
number of odd-degree vertices, so x and y are in one component.
In particular K_h contains an x-to-y nearest-neighbor path.

The following deterministic fact holds for any finite K containing
such a path. Put D=||x-y||_infinity and choose a coordinate i with
|x_i-y_i|=D. Every integer layer between x_i and y_i contains a
K-incident vertex. Choose a different coordinate j. In each layer,
maximize the j coordinate over all K-incident vertices in that
layer; the finite nonempty set has a maximizer v. It has deg_K(v)>0,
but (v,v+e_j) is not in K: that would give a larger K-incident vertex
in the same layer. Thus deg_K(v)<6. Different layers give different
mixed vertices, proving

\[
 b(K)\ge D+1
 \quad\hbox{if K contains an x-to-y path and }x\ne y.
 \tag{VI20}
\]

This proof does not require K itself to be a path. With the separate
diagonal empty-history convention, it follows globally that
D<=b(K_h).

Also, a nonempty finite K always has a mixed vertex: take a
K-incident vertex maximal in one coordinate over all K endpoints.
Its positive-direction edge in that coordinate cannot belong to K.
Consequently

\[
 b(K)=0\ \Longleftrightarrow\ K=\varnothing,\qquad
 \{b(K_h)=0\}=\{x=y\}\quad\hbox{under the original }\nu_w.
 \tag{VI21}
\]

The second equivalence uses the genuine diagonal convention and VI19.
It would not be a statement about arbitrary modified history rules.

## 7. Gaussian source displacement and the actual diagonal mass

For every real N>=4, preserve the existing definitions

\[
 \begin{split}
 g_N(x)&=e^{-|x|_2^2/N^2},&
 A_N^2&=\sum_{x,y}g_N(x)g_N(y)G_E(x,y),\\
 w_N&=g_N/A_N,&
 \Gamma_N&=\sum_x g_N(x)G_E(0,x),&
 n_N&=N^3/\Gamma_N .
 \end{split}
 \tag{VI22}
\]

Here V_E(w_N)=1, Gamma_N>=1, and all sums are finite. The deterministic
count scale n_N is PW12, not a new normalization of the field or
an identification with PB's n_eff,N.

The adopted PB28--PB31 estimates for the actual covariance are

\[
 \sup_x(g_N*G_E)(x)=\Gamma_N,\qquad
 A_N^2\ge c_GN^3\Gamma_N,\qquad
 \Gamma_N\le C_{\rm IR}N^2,\qquad
 c_G=e^{-3/2}(3/4)^3.
 \tag{VI23}
\]

The spectral statement used in PB represents the full covariance,
without an omitted zero-mode atom. A pointwise infrared bound in
real space is not being inferred here.

Let D_N(r)=sum_x g_N(x)g_N(x+r). Cauchy--Schwarz gives
D_N(r)<=D_N(0). The one-dimensional decreasing Gaussian sum
satisfies sum_j exp(-2j^2/N^2)<=1+sqrt(pi/2)N. Thus

\[
 D_N(r)\le D_N(0)\le C_DN^3,\qquad
 C_D=(1/4+\sqrt{\pi/2})^3.
 \tag{VI24}
\]

The exact pair marginal, before any statement about a history, is

\[
 \nu_{w_N}(\|x-y\|_\infty\le B)
 =\frac1{A_N^2}
      \sum_{\|r\|_\infty\le B}D_N(r)G_E(0,r)
 \qquad(B\ge0).
 \tag{VI25}
\]

Define chi_R=sum_(||r||_infinity<=R) G_E(0,r) for integer R>=0.
For R>=4, g_R(r)>=e^(-3) on this cube, so VI23 gives
chi_R<=e^3 Gamma_R<=e^3 C_IR R^2. For R=0,1,2,3, use
0<=G_E<=1 and at most 7^3 vertices. Thus a constant

\[
 C_\chi=\max\{7^3,e^3C_{\rm IR}\}
 \quad\hbox{satisfies}\quad
 \chi_R\le C_\chi(1+R)^2
 \quad\hbox{for every integer }R\ge0 .
 \tag{VI26}
\]

Combining VI20, the diagonal convention, and VI23--VI26 proves,
with C_b=C_D C_chi/c_G, the original-prior lower-tail bound

\[
 \boxed{\quad
 \nu_{w_N}(b(K_h)\le B)
 \le \min\left\{1,\frac{C_b(1+B)^2}{\Gamma_N}\right\}
 \quad (B\ge0,\ N\ge4\hbox{ real}).
 \quad}
 \tag{VI27}
\]

It is an unweighted probability under the same nu, not a
source-cost tilt, and includes every history branch and all zero
queries. No tail or moment of |K_h| is assumed.

The diagonal has an exact mass d_N=D_N(0)/A_N^2. For its lower bound,
restrict the sum in D_N(0) to |x_i|<=floor(N/2). Every term there
is at least e^(-3/2), and there are at least
(N-1)^3>=(3N/4)^3 lattice points. Thus D_N(0)>=c_G N^3.
The same Gaussian sum used in PW gives

\[
 W_{g_N}\le C_WN^3,\qquad C_W=(1/4+\sqrt\pi)^3,\qquad
 A_N^2=\sum_xg_N(x)(g_N*G_E)(x)
       \le C_WN^3\Gamma_N.
 \tag{VI28}
\]

The last inequality uses the exact original convolution maximum
in VI23. It introduces no current-based or alternate-source input.
Together with VI21, VI23 and VI24,

\[
 \frac{d_-}{\Gamma_N}
 \le \nu_{w_N}(b=0)
   =\nu_{w_N}(x=y)
   =d_N
 \le\frac{d_+}{\Gamma_N},\qquad
 d_-=\frac{c_G}{C_W},\quad d_+=\frac{C_D}{c_G}.
 \tag{VI29}
\]

This microscopic atom must not be silently conditioned away.

## 8. Actual joint-label lower tails and negative moments

Write nu_N=nu_(w_N) and Q_N=Q_(w_N). For any integer-valued
nonnegative b and 0<r<1, Tonelli gives the exact identity

\[
 E r^b=(1-r)\sum_{j=0}^\infty r^j\,\mathbf P(b\le j).
 \tag{VI30}
\]

Indeed, for a fixed b, the right-hand summation starts at j=b.
Using VI27 and the elementary differentiated geometric sum yields,
for every lambda>0,

\[
 E_{\nu_N}e^{-\lambda b}
 \le \frac{C_b}{\Gamma_N}
      \frac{1+e^{-\lambda}}{(1-e^{-\lambda})^2}.
 \tag{VI31}
\]

For every real m>=0 split on b<=m/a. On its complement, k<=m
implies k<=ab, so VI15 gives

\[
 \begin{split}
 \mathbf Q_N(k\le m)
 &\le\nu_N(b\le m/a)+E_{\nu_N}e^{-\gamma b}\\
 &\le\min\left\{1,\frac{C_k(1+m)^2}{\Gamma_N}\right\},
 \end{split}
 \tag{VI32}
\]

where, for example,

\[
 C_k=C_b\left[
 a^{-2}+\frac{1+e^{-\gamma}}{(1-e^{-\gamma})^2}
 \right]
 \tag{VI33}
\]

works for all real N>=4. The final bound by 1 is taken separately.
This is the true unweighted joint probability, before or after adding
the conditionally independent fresh lower FK sample.

The zero-count sector also has a matching microscopic lower bound.
The diagonal history forces K=B=empty and k=0. Conversely, use the
zero-count part of VI15 and VI31 with lambda=theta/27. Therefore

\[
 \frac{d_-}{\Gamma_N}
 \le\mathbf Q_N(k=0)
 \le\frac{C_b}{\Gamma_N}
       \frac{1+e^{-\theta/27}}{(1-e^{-\theta/27})^2}.
 \tag{VI34}
\]

This is a two-sided order estimate, not equality between the
events k=0 and x=y. A nonempty K may receive a vacuum label with
empty boundary.

Here is the full original-law negative-moment consequence. For
X=b under nu_N or X=k under Q_N, use respectively C=C_b or C=C_k.
For alpha>0, Tonelli gives

\[
 E(1+X)^{-\alpha}
 =\alpha\int_0^\infty
           (1+x)^{-\alpha-1}\mathbf P(X\le x)\,dx .
 \tag{VI35}
\]

Apply the corresponding lower-tail bound and split at
T-1, T=sqrt(Gamma_N)>=1. The low part is at most
(alpha C/Gamma_N) integral_1^T y^(1-alpha)dy; the high part is
at most T^(-alpha). It follows for all real N>=4 that

\[
 E(1+X)^{-\alpha}\le
 \begin{cases}
 \displaystyle
  \left(1+\frac{\alpha C}{2-\alpha}\right)
                \Gamma_N^{-\alpha/2},&0<\alpha<2,\\[2mm]
 \displaystyle
  \frac{1+C\log\Gamma_N}{\Gamma_N},&\alpha=2,\\[2mm]
 \displaystyle
  \left(1+\frac{\alpha C}{\alpha-2}\right)
                \Gamma_N^{-1},&\alpha>2 .
 \end{cases}
 \tag{VI36}
\]

The same diagonal atom supplies E(1+X)^(-alpha)>=d_-/Gamma_N
for both choices of X and every alpha>0. Hence the alpha>2 line
is a genuine two-sided Theta(Gamma_N^(-1)) estimate. No matching
lower power for 0<alpha<2 or logarithmic lower factor at alpha=2
is claimed. VI18 separately compares the two actual negative
moments with constants for each alpha.

The already proved NG30 input is Gamma_N>=c_chi N^(4/3) for all
real N>=4. It supplies Gamma_N to infinity; that divergence is
not inferred merely from the name critical. Equations VI27 and
VI32 imply

\[
 b(K_h)\longrightarrow\infty\text{ in }\nu_N\text{-probability},
 \qquad
 k\longrightarrow\infty\text{ in }\mathbf Q_N\text{-probability},
 \tag{VI37}
\]

and, for every deterministic nonnegative real cutoff
B_N=o(sqrt(Gamma_N)), the entire sectors b<=B_N and k<=B_N
have their respective original probabilities tending to zero.
All these limits are through real N, without a selected subsequence.

## 9. A necessary window in the history interface itself

For fixed h, choose nonnegative summable probes f_h,g_h bounded by
w before sampling the additional vacuum configuration. In the
fresh lower FK law phi_H and for the finite even set A, enumerate
all A-odd clusters, including clusters with zero probe mass.
The probe mass is M_f(C)=sum_(x in C) f_x, and likewise for g.
Their number r is even. Define

\[
 m_A(f,g)=\min_{\mathcal P}
       \sum_{\{i,j\}\in\mathcal P}
            \bigl(M_f(C_i)M_g(C_j)+M_f(C_j)M_g(C_i)\bigr),
 \qquad e_A^H(f,g)=\varphi_Hm_A(f,g),
 \tag{VI38}
\]

where the minimum runs over perfect matchings of all r odd clusters
and equals zero when r=0. Put
M_K(f,g)=sum_B q_K(B)e_(partial B)^H(f,g).
For A empty, e_A=0.

For nonnegative mixed probes, the completely reviewed PMB/PW
inputs, with C_0=2e^(12 beta_c), are

\[
 \begin{split}
 e_A^H(f,g)
 &\le\min\left\{
 C_0 |A|F_{*,H}^fF_{*,H}^g,\,
 \frac{3C_0W_fW_g}{|A|+1}\right\},\\
 0\le\mathcal M_K(f,g)
 &\le R_K(f,g)\le L_K(f,g)\le V_E(f,g).
 \end{split}
 \tag{VI39}
\]

The first bound also holds for A empty by its zero cost. Here
F_(star,H)^f=sup_x sum_y f_y G_H(x,y) and W_f=sum_x f_x.
For precision, S_(f,g)^H=sum_C M_f(C)M_g(C),
R_K(f,g)=psi_K S_(f,g)^H-phi_H S_(f,g)^H, and
L_K(f,g)=V_E(f,g)-V_H(f,g), where
V_J(f,g)=sum_(x,y) f_x g_y G_J(x,y).
Thus R_K compares the same H-cluster source product under the true
upper restriction and fresh lower law. No intermediate restoring
graph is used.

Average the first line under the actual q_K. VI6 and VI14 give

\[
 \mathcal M_K(f,g)\le
 \min\left\{
 C_0 b(K)F_{*,H}^fF_{*,H}^g,\,
 \frac{81C_0W_fW_g}{\theta(b(K)+1)}
 \right\}.
 \tag{VI40}
\]

For w=w_N and 0<=f_h,g_h<=w_N, PB/PW source domination gives
F_(star,H)^f,F_(star,H)^g<=Gamma_N/A_N and
W_f,W_g<=C_WN^3/A_N. Consequently, with

\[
 a_0=C_0/c_G,\qquad
 b_0=3C_0C_W^2/c_G,\qquad
 B_0=\frac{27}{\theta}\,b_0,\qquad v_N(h)=b(K_h)/n_N,
 \tag{VI41}
\]

the entire q-averaged cost at each original history obeys

\[
 0\le\mathcal M_{K_h}(f_h,g_h)
 \le\min\left\{
 1,\ a_0\,\frac{b(K_h)}{n_N},\quad
       B_0\,\frac{n_N}{b(K_h)+1}\right\}.
 \tag{VI42}
\]

The constant 1 is a per-history consequence of the second line
of VI39 and V_E(w_N)=1. It is not a bound on every unaveraged
FK configuration's matching cost. The q average is taken first.

Write Mbar_N=E_(nu_N) M_(K_h)(f_h,g_h). For 0<s<T<infinity,
partition the original histories by v_N<=s, s<v_N<T, and v_N>=T.
On these three sets VI42 gives respectively a_0s, 1, and B_0/T.
Therefore

\[
 0\le\overline{\mathcal M}_N
 \le a_0s+B_0/T+\nu_N(s<v_N<T),\qquad
 \overline{\mathcal M}_N\le1.
 \tag{VI43}
\]

For 0<delta<=1 take s_delta=delta/(4a_0) and
T_delta=4B_0/delta. The explicit positive constants have
a_0 B_0>1, so 0<s_delta<T_delta. Whenever Mbar_N>=delta,

\[
 \boxed{\quad
 \nu_N\!\left(s_\delta n_N<b(K_h)<T_\delta n_N\right)
        \ge\delta/2 .
 \quad}
 \tag{VI44}
\]

Thus a positive liminf of the whole matching mean requires
positive unweighted original-history mass in one fixed positive
finite interface window. A positive limsup gives this conclusion
along its corresponding subsequence. No such positive mean or
window mass is established here.

Conversely, if nu_N(s<v_N<T) tends to zero for every fixed
0<s<T<infinity, VI43, followed by s down to zero and T up to
infinity, proves Mbar_N to zero. Either v_N to zero or v_N to
infinity in nu_N-probability is sufficient. These are conditional
criteria, not newly proved properties of the original family.

These bounds include genuine far masks whenever the probes are
chosen from h before the vacuum label and are dominated by w_N.
A small matching certificate gives no upper bound on the true
response R_K; the direction of VI39 forbids that inference.

## 10. Completed entropy and the unclosed scale gap

Let d_infinity(K)=KL(psi_K || phi_H) on the full outside-edge
sigma field. The completely reviewed IE30 theorem gives constants
0<c_-<=c_+<infinity, depending only on the original model, such that

\[
 c_-b(K)\le d_\infty(K)\le c_+b(K).
 \tag{VI45}
\]

The upper restriction psi_K and true K-deleted FK law phi_H in
VI45 are not the vacuum law in VI3. Using their common deterministic
interface quantity and VI18 yields the extended-value comparison

\[
 c_-E_{\mathbf Q_w}k
 \le \mathcal D_w^\infty
      :=E_{\nu_w}d_\infty(K_h)
 \le \frac{c_+}{\theta}E_{\mathbf Q_w}k.
 \tag{VI46}
\]

In particular completed original averaged entropy is finite if and
only if the actual added-vacuum boundary count has finite mean.
This identifies a finiteness criterion, not the two joint laws.
No fixed-N finiteness is proved.

The same interface proof also recovers the completed-entropy
sqrt(Gamma_N) lower rate already proved by LE3/LE35. It is not
a new rate claim. In VI27 take
B=(sqrt(Gamma_N/(2C_b))-1)_+. When B>0 its lower-tail probability
is at most 1/2, hence E b>=B P(b>B)>=B/2; at B=0 the bound is
trivial. Therefore, with extended expectations,

\[
 E_{\nu_N}b\ge
 \frac12\left(\sqrt{\frac{\Gamma_N}{2C_b}}-1\right)_+,\qquad
 \mathcal D_N^\infty\ge
 \frac{c_-}{2}
       \left(\sqrt{\frac{\Gamma_N}{2C_b}}-1\right)_+.
 \tag{VI47}
\]

Together with VI18 this also forces E_Q k to grow at least as
sqrt(Gamma_N) for large N. Thus completed averaged entropy diverges;
the bound permits infinity at an individual N. This does not give
a response lower bound or a useful finite-prefix efficiency estimate.
Fair finite-prefix entropy claims still require the observer and
sigma-field conditions in IE/LE.

The proven lower-tail scale is sqrt(Gamma_N). The matching window
scale remains n_N=N^3/Gamma_N. Their ratio satisfies

\[
 \frac{n_N}{\sqrt{\Gamma_N}}
       =\frac{N^3}{\Gamma_N^{3/2}},\qquad
 C_{\rm IR}^{-3/2}
 \le\frac{n_N}{\sqrt{\Gamma_N}}
 \le c_\chi^{-3/2}N,
 \tag{VI48}
\]

using exactly the PB upper and credited NG lower bounds.
No uniform upper bound on this ratio, exact Gamma exponent,
or regular variation is proved. Lower-tail nondegeneracy at
sqrt(Gamma_N) does not pay the fixed n_N-window in VI44.
Nor does a large number of genuine vacuum odd endpoints force
a positive mass for their fresh-lower-FK matching sources.

## 11. Limits, provenance and the original question

The limiting order in this manuscript is fixed. First fix finite K
and its finitely many selected cycles, prove the vacuum identities
in free boxes, and pass the canonical finite-pattern vacuum limit.
The outside-cycle conditional specification is justified explicitly
in section 3.2. The original proper history is used only after that
fixed-K statement; its K_h is finite almost surely. All averages of
nonnegative terms are then under exactly nu_w and q_(K_h).

For the matching inputs, PM36/PMB/PW already prove the finite-box
to original infinite lower-FK passage for fixed K, parity set,
and finite probe support, followed by truncation of the summable
probes. Their common domination by W_f W_g at fixed w pays the
source limit. No increasing-N source is interchanged with an
unpaid finite-box history tail. Only after this fixed-source passage
are the all-real Gaussian estimates and their N limits taken.

The mathematical input boundaries are as follows:

- [IE30 main](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/interface-completed-entropy-batch-30.md) and its
  [complete review](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/msg/review-interface-completed-entropy-batch-30.md):
  the existing mixed-pair plaquette geometry and completed-entropy
  comparison through this exact b(K). Their FK KL bounds do not
  themselves prove the new vacuum conditional law.
- [PM36 main](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/parity-cluster-matching-response-batch-36.md) and its
  [complete review](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/msg/review-parity-cluster-matching-batch-36.md):
  the true q_K, canonical vacuum finite-pattern limit, same-H response
  certificate and fixed-source/history passage.
- [PMB main](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/linear-parity-matching-budget-candidate.md) and its
  [complete review](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/msg/review-linear-parity-matching-budget-candidate.md),
  followed by [PW38 main](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/parity-window-matching-budget-batch-38.md) and its
  [complete review](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/msg/review-parity-window-matching-budget-batch-38.md):
  the linear and reciprocal full matching costs and the original
  q-averaged mixed response comparison. Their reciprocal FK odd-cluster
  count is a different random variable from the vacuum k here.
- [PB18](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/pinned-prefix-budget-batch-18.md):
  the exact full-covariance Gaussian field maximum, all-real convolution
  bound and infrared Gamma upper bound.
- [NG24](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/native-gaussian-prefix-entropy-batch-24.md) and its
  [complete review](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/msg/review-native-gaussian-prefix-entropy-batch-24.md):
  the actual proper-history setting and credited critical
  Gamma_N>=c_chi N^(4/3), used only where stated.
- [LE27](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/fair-low-prefix-entropy-batch-27.md):
  the prior completed-entropy sqrt(Gamma_N) lower rate and the
  observer/complete-record qualifications. VI47 rederives that
  rate from the new interface lower-tail bound; it is not presented
  as an improvement over LE3/LE35.
- The direct [SP source at its immutable pin](https://github.com/TheorySwampland/ising-model/blob/63a39a234d604e289221b6c7de66893e6e23f8b2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/source-pair-response.md)
  records the exact odd-trail/query distinction, diagonal convention
  and adopted HC completion. The new direct reading was its full
  LF70--180 range, not a new full reading of all SP or HC.

The two authors' convergent geometry/vacuum formation and their
subsequent distinct contributions, actual source reading ranges,
and later review/acceptance chronology are recorded in the
[formation record](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/msg/formation-vacuum-parity-interface-batch-39.md).
The prior IE, NG and LE authorship of /root/remote_intake, and PM/PMB/PW
authorship of /root/linear_response, are author source relationships,
not independent votes on this new batch.

No numerical experiment, simulation, enumeration, CAS computation
or executable proof checker was used. Document metadata checks are
separate. No predecessor or peer file is modified. This manuscript
does not prove positive original far two-cluster source mass, positive
matching mean, a positive outside-response limit, pure-power field
normalization, unique all-real continuum field or mixed moments,
non-Gaussianity, Osterwalder--Schrader properties, or Möbius/conformal
covariance. Every unpaid original field-goal quantifier remains OPEN.
