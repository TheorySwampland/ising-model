# One positive probe, Gaussian field approximation, and actual histories

**Unit:** Ising 3.3.10.  
**Batch:** 14, 2026-10-12 UTC.  
**Author:** /root / Lacia.  
**Read baseline:** 63a39a234d604e289221b6c7de66893e6e23f8b2.  
**Status:** LY1--LY27, LY15a and the complete v2 passed the
[full nonauthor review](lee-yang-history-criterion-review.md) by
/root/critical_screen. The reviewed mathematical freeze is Git blob
25483c6fff153f1bc9fcbee25b72687d334b751c, 27,710 bytes / 575 LF.
The author read the entire 598-line review, Git blob
09acccac95c138aa1a1711ad480c4e07e76401fc, and accepted its complete
conditional scope. No mathematical or textual request remained.
Only this status changed after review; Section 0 through EOF remains
byte-identical to the reviewed v2. Author readback is not a second
independent review. The original non-Gaussian conformal scaling-limit
problem remains open.

## 0. Result and its role

Under the existing one-bump second-moment premise M0, the vanishing
fourth deficit of **one fixed, everywhere strictly positive Schwartz
function** is equivalent to Gaussian approximation of the whole original
Ising field, with the covariance at that same mesh. All fixed real
Schwartz mixed moments and all finite-source entire generating functions
are included. A comparison in a fixed separable Hilbert space also
converges in bounded-Lipschitz distance. No covariance limit is presumed.

Consequently SP's small actual source-pair query budget implies this
whole-field Gaussian conclusion, rather than only a Gaussian four-point
function. Conversely, every non-Gaussian limiting field in the stated
moment class has a strictly positive fourth deficit on every such probe.
For the target normalization, that forces a positive amount of the actual
history mass onto at least order \(a^{-2\Delta}\) queries.

The Lee--Yang product and the Gaussian classification from vanishing
cumulants are classical results of Newman [N75]. No priority is claimed
for them. The work here is the explicit single-probe, signed-test,
same-mesh field-law transfer and its connection to the exact SP/PV
history experiment. Neither a non-Gaussian amplitude nor the retained
stress estimate GT27 is proved by this transfer.

## 1. Original state, meshes, and the one-probe deficit

Use exactly \(\mu=\mu^f_{\beta_c}\), the zero-field critical free NN
Ising state on \(\mathbb Z^3\). On an arbitrary original mesh set
\(\mathcal A\subset(0,1/4]\), take real \(b_a\ne0\) and put
\[
 X_a(f)=b_a\sum_x f(ax)\sigma_x,\qquad
 Q_a(f,h)=\mu[X_a(f)X_a(h)].
 \tag{LY1}
\]
All mesh limits below stay in \(\mathcal A\). M0 means that one fixed
\(\rho\in\mathcal S(\mathbb R^3;\mathbb R)\), with
\(\rho\ge0\) and \(\rho\ge1\) on \([-2,2]^3\), satisfies
\[
 \sup_{a\in\mathcal A}Q_a(\rho,\rho)\le\mathfrak M<\infty.
 \qquad
 W(f)=\sum_{z\in\mathbb Z^3}\sup_{z+[0,1)^3}|f|.
 \tag{LY2}
\]
The already proved M9/M15/M16 give, for real or complex tests and
also for the pointwise envelopes of finite \(W\),
\[
 \begin{split}
 |Q_a(f,h)|&\le\mathfrak M W(f)W(h),\\
 \mu|X_a(f)|^{2m}&\le(2m-1)!!\,\mathfrak M^m W(f)^{2m},\\
 \mu e^{tX_a(f)}&\le e^{t^2\mathfrak M W(f)^2/2}
                 \quad(t\in\mathbb R,\ f\text{ real}).
 \end{split}
 \tag{LY3}
\]
Mixed moments have the product-of-\(W\) version of the second line.
Every fixed-mesh spin sum converges absolutely, uniformly in the spin
configuration. These facts do not assert that any mesh limit exists.

Fix once and for all
\[
 g\in\mathcal S(\mathbb R^3;\mathbb R),\qquad g(y)>0
 \text{ for every }y\in\mathbb R^3,
 \quad
 V_a=Q_a(g,g),\quad d_a=3V_a^2-\mu X_a(g)^4.
 \tag{LY4}
\]
For example \(g(y)=e^{-|y|^2}\) is allowed. This probe need not be
the M0 platform \(\rho\). The normalization is unchanged.
Write \(U_{n,a}(f_1,\ldots,f_n)\) for the joint cumulant of these
linear fields. Spin reversal makes every odd cumulant zero.
The sign and Jensen's inequality give
\(0\le d_a\le2V_a^2\le2\mathfrak M^2W(g)^4\).

## 2. Classical scalar input, with the infinite-state passage

For a nonnegative real source \(h\) with finite \(W(h)\), the scalar
variable \(X_a(h)\) has Lee--Yang type. At a fixed mesh this follows
first for finite source sets in finite free boxes from [N75, Theorem 1].
A negative \(b_a\) is removed in law by global spin reversal.
For a fixed finite source set, the free-box limit of the generating
functions is locally uniform in the complex argument, because the spin
sum is deterministically bounded. Next enlarge the source set.
The deterministic \(\ell^1\) tail gives locally uniform convergence
again. Hurwitz's theorem preserves absence of zeros off the imaginary
axis; the limit is not identically zero since its value at zero is one.

The ordinary pairing bound with this nonnegative source gives
\(\mu e^{tX_a(h)}\le e^{t^2Q_a(h,h)/2}\). Thus the limiting entire
function has the growth required by [N75, Proposition 2]. Its product is
\[
 F_{a,h}(z)=\mu e^{zX_a(h)}
       =e^{Bz^2}\prod_j(1+r_jz^2),\qquad
 B\ge0,\ r_j>0,\quad \sum_jr_j<\infty.
 \tag{LY5}
\]
The parameters in this line depend on \(a,h\). An empty product is
allowed. Expanding its logarithm near zero gives, with
\(V(h)=Q_a(h,h)\) and \(D(h)=-U_{4,a}(h,h,h,h)\),
\[
 V(h)=2\left(B+\sum_jr_j\right),\qquad
 D(h)=12\sum_jr_j^2,\qquad
 U_{2m,a}(h^{\otimes2m})
   =(-1)^{m-1}\frac{(2m)!}{m}\sum_jr_j^m\quad(m\ge2).
 \tag{LY6}
\]
These are the classical scalar identities; higher *mixed pointwise*
cumulant signs are not asserted. Two useful consequences, obtained
respectively from \(\sum r^m\le(\sum r^2)(\sum r)^{m-2}\)
and \(\sum r^m\le(\sum r^2)^{m/2}\), are
\[
 |U_{2m,a}(h^{\otimes2m})|
 \le\min\left\{
 \frac{(2m)!}{12m}D(h)\left(\frac{V(h)}2\right)^{m-2},\
 \frac{(2m)!}{m}\left(\frac{D(h)}{12}\right)^{m/2}
 \right\}.
 \tag{LY7}
\]
In particular \(D(h)=0\) makes this scalar law Gaussian, including
the zero Gaussian. This implication would be false for arbitrary laws.

For an optional quantitative scalar version, set
\(\theta=R^2\sqrt{D(h)/12}\). If \(\theta<1\), the product has
no zero in \(|z|\le R\), and the analytic logarithm fixed at zero obeys
\[
 \sup_{|z|\le R}
 \left|\log F_{a,h}(z)-\tfrac12V(h)z^2\right|
 \le \frac{D(h)R^4}{24(1-\theta)}.
 \tag{LY8}
\]
Indeed \(\max_jr_j\le\sqrt{D(h)/12}\), and the absolute logarithmic
remainder is bounded by
\(\sum_j |r_jz^2|^2/[2(1-\theta)]\). No logarithm is being continued
through a Lee--Yang zero. LY8 is not needed for the signed-field proof.

## 3. A positive four-point kernel controls signed compact tests

SP7--SP11 prove on the original state, including repeated labels,
\[
 D_4(x_1,x_2,x_3,x_4):=
 \sum_{\text{three pairings}}G_{ij}G_{kl}
       -\mu(\sigma_{x_1}\sigma_{x_2}\sigma_{x_3}\sigma_{x_4})\ge0.
 \tag{LY9}
\]
Its physical source sum is \(-U_{4,a}\). Hence if
\(0\le h\le A g\) pointwise,
\[
 0\le D(h)\le A^4d_a,\qquad
 0\le V(h)\le A^2V_a.
 \tag{LY10}
\]
The second inequality uses \(G\ge0\). The first is an inequality of
absolutely convergent source sums at the original mesh, with all
coincidences kept. No separated-point limit or distributional contact
extension is needed.

Now take \(n=2m\ge4\) real compactly supported smooth functions
\(f_1,\ldots,f_n\). Because \(g\) is strictly positive on their compact
support, finite constants \(c_i\ge0\) exist with \(|f_i|\le c_i g\).
Put \(C=\sum_i c_i\) and, for \(\epsilon\in\{-1,1\}^n\),
\[
 h_\epsilon=Cg+\sum_{i=1}^n\epsilon_i f_i,
             \qquad 0\le h_\epsilon\le2Cg.
\]
For any symmetric \(n\)-linear form \(T\), the offset polarization is
\[
 T(f_1,\ldots,f_n)=
 \frac1{2^n n!}\sum_{\epsilon\in\{-1,1\}^n}
       \left(\prod_i\epsilon_i\right)T(h_\epsilon^{\otimes n}).
 \tag{LY11}
\]
To verify it, expand the right side. Summing signs kills a monomial
unless every \(f_i\) occurs an odd positive number of times. Its total
degree is exactly \(n\), so every \(f_i\) occurs once and no offset
factor remains. The surviving coefficient is \(2^n n!\).

Apply LY11 to \(U_{n,a}\), then LY7 and LY10. This gives the explicit
compact-test estimate
\[
 \boxed{\quad
 |U_{2m,a}(f_1,\ldots,f_{2m})|
 \le(2C)^{2m}\min\left\{
 \frac{d_a V_a^{m-2}}{12m\,2^{m-2}},\
 \frac{d_a^{m/2}}{m\,12^{m/2}}\right\}.
 \quad}
 \tag{LY12}
\]
If every \(f_i=0\), this is interpreted as zero. For degree four
the direct bound \(|U_{4,a}(f_1,\ldots,f_4)|\le d_a\prod_i c_i\)
is sharper. The displayed general argument has a different purpose:
it handles signed mixed higher cumulants using only nonnegative scalar
Lee--Yang probes, without assuming a higher mixed sign theorem.

## 4. Every fixed Schwartz moment and entire source functional

Suppose \(d_a\to0\). For a finite compact-test list, the
moment--cumulant formula is a finite sum over partitions of its labels.
Singleton and odd blocks vanish. Partitions made only of pairs give
exactly the Wick sum formed from \(Q_a\). Every other surviving
partition has a block of even size at least four, whose cumulant is
bounded by LY12. All its remaining blocks are uniformly bounded by
LY3 or LY12. Since \(d_a\) itself is bounded, this proves
\[
 \left|\mu\prod_{i=1}^{2m}X_a(f_i)
     -\sum_{\pi\in\mathfrak P_{2m}}
           \prod_{\{i,j\}\in\pi}Q_a(f_i,f_j)\right|
       \le C_{m,\mathbf f,g,\mathfrak M}\,d_a
       \quad(f_i\in C_c^\infty).
 \tag{LY13}
\]
The constant is finite for this fixed family; it is not uniform over
growing supports or over all tests dominated in an unrelated norm.

For arbitrary fixed real \(f_i\in\mathcal S\), choose a common smooth
cutoff \(\chi_R\), equal to one on a ball of radius \(R\), and put
\(f_i^R=\chi_R f_i\). The bounds \(0\le\chi_R\le1\) and rapid decay
give \(W(f_i-f_i^R)\to0\). Telescoping the product and using the
mixed version of LY3 controls its change by
\[
 (2m-1)!!\,\mathfrak M^m
 \sum_i W(f_i-f_i^R)\prod_{j\ne i}W(f_j).
 \tag{LY14}
\]
The Wick sum has the same bound for its change: expand every affected
covariance into its changed source and use the first line of LY3.
Apply LY13 at fixed \(R\), take \(a\to0\), and then \(R\to\infty\).
It follows that for every fixed Schwartz family
\[
 \boxed{\quad
 \mu\prod_{i=1}^{2m}X_a(f_i)
     -\sum_{\pi\in\mathfrak P_{2m}}
          \prod_{\{i,j\}\in\pi}Q_a(f_i,f_j)\longrightarrow0.
 \quad}
 \tag{LY15}
\]
Odd moments are already zero. The two-stage argument is essential:
an arbitrary Schwartz function need not be bounded by a constant times
the particular \(g\) chosen in LY4. No such domination is assumed.

There is also a quantitative positive-amplitude localization. Put
\(g_R=\chi_R g\), where the same cutoff has \(0\le\chi_R\le1\),
and define \(d_a(h)=-U_{4,a}(h,h,h,h)\). Positivity of LY9 and
\(D_4\le\sum_{\text{three pairings}}G_{ij}G_{kl}\) give
\[
 0\le d_a(g)-d_a(g_R)
       \le12\mathfrak M^2W(g)^3W(g-g_R).
 \tag{LY15a}
\]
Indeed telescope the four source slots. Every resulting nonnegative
term has one source \(g-g_R\), and its other three sources are each
bounded by \(g\). The three Wick products and LY3 bound that term
by \(3\mathfrak M^2W(g-g_R)W(g)^3\); sum its four possible positions.
Thus if \(\liminf_a d_a(g)\ge d_0>0\), a sufficiently large *fixed*
\(R\) gives \(\liminf_a d_a(g_R)\ge d_0/2\).
This transfers a proved full-support amplitude to some fixed compact
probe under M0. It neither chooses a preassigned compact probe nor
establishes the initial positive amplitude. A merely normalized Binder
lower bound without a variance lower bound cannot replace that input.

For \(f_1,\ldots,f_k\in\mathcal S\) real, define
\[
 F_a(\mathbf z)=\mu\exp\!\left(\sum_i z_iX_a(f_i)\right),\qquad
 P_a(\mathbf z)=\exp\!\left(\tfrac12
                 \sum_{i,j}z_i z_jQ_a(f_i,f_j)\right).
 \tag{LY16}
\]
Both are entire on \(\mathbb C^k\). Their homogeneous Taylor terms
of total degree \(2m\) are bounded in absolute value by
\[
 \frac1{m!}
       \left(\frac{\mathfrak M}2
                  \left(\sum_i|z_i|W(f_i)\right)^2\right)^m.
\]
For \(F_a\), this is M's pairing bound applied to the complex linear
combination; for \(P_a\), it follows from LY3 and the exponential
series. The resulting common tail is uniform on every compact set.
LY15 makes every fixed Taylor coefficient difference vanish.
Truncate the Taylor series and then remove the common tail to obtain
\[
 \sup_{\mathbf z\in K}|F_a(\mathbf z)-P_a(\mathbf z)|\to0
 \quad(K\subset\mathbb C^k\text{ compact}).
 \tag{LY17}
\]
Cauchy's integral formula on a slightly larger polydisc proves the
same assertion for every fixed finite source derivative. These are
fixed linear source derivatives. A mesh-dependent sum of stress
insertions is not among the conclusions.

## 5. Gaussian comparison laws in one common field space

For completeness this section makes the whole-law assertion concrete.
Use the already audited DS24--DS29 and GR3--GR8 spaces, for one fixed
integer \(s>3\):
\[
 H_{j,s}=\overline{C_c^\infty}^{\|\cdot\|_{j,s}},\quad
 \|f\|_{j,s}^2=\sum_{|\alpha|\le j}\int
              (1+|y|^2)^s|\partial^\alpha f(y)|^2dy,
 \qquad E_0=H_{2,s}^*,\quad E=H_{3,s+1}^*.
 \tag{LY18}
\]
The field is an \(E_0\)-valued random variable. A translated local
\(H^2\) evaluation estimate gives
\(\|\delta_y\|_{E_0}\le C(1+|y|^2)^{-s/2}=:\rho_0(y)\), with
\(W(\rho_0)<\infty\). The defining field series converges absolutely
in \(E_0\) at fixed mesh. Expanding its squared norm, using \(G\ge0\),
and applying M9 to \(\rho_0\) give
\[
 \sup_a\mu\|X_a\|_{E_0}^2
     \le\mathfrak M W(\rho_0)^2=:C_0<\infty.
 \tag{LY19}
\]
This also supplies the required strong measurability and covariance
operator: the spin-to-field map is a uniform limit of finite-coordinate
continuous maps at each mesh.

Let \(S_a=\mu[X_a\otimes X_a]\) be its positive trace-class covariance
operator on the real Hilbert space \(E_0\). It has trace at most \(C_0\).
Using an orthonormal eigenbasis, the series
\(Z_a=\sum_j\sqrt{\lambda_{a,j}}\,\xi_j e_{a,j}\), with independent
standard real Gaussian \(\xi_j\), converges in \(L^2(E_0)\).
It defines a centered Gaussian comparison law \(\gamma_a\) whose
covariance on Schwartz tests is exactly \(Q_a\), and
\(E\|Z_a\|_{E_0}^2\le C_0\). The field \(X_a\) has not been replaced
in the original model; \(\gamma_a\) is a comparison probability.

The embedding \(J:E_0\to E\) is compact and injective. The short
argument behind GR8 is as follows. On a fixed ball, a bounded sequence
in \(H_{3,s+1}\) is precompact in \(H^2\). Outside radius \(R\), its
weighted \(H_{2,s}\) squared tail is bounded by its stronger norm
times \((1+R^2)^{-1}\). A diagonal argument proves compactness of
\(H_{3,s+1}\hookrightarrow H_{2,s}\); density of the common smooth
core gives injectivity of its adjoint. The image under \(J\) of a
closed \(E_0\) ball is compact: a weakly convergent Hilbert subsequence
has a strongly convergent image with its limit still in that image.
Markov's inequality and LY19 therefore make both \(\mu_a\), the
\(E\)-law of \(X_a\), and \(\gamma_a\), now viewed on \(E\), uniformly
tight. The continuous injective map \(E\to\mathcal S'\) also respects
the strong Schwartz-dual topology.

Let \(d_{\rm BL,E}\) denote bounded-Lipschitz distance on this separable
Hilbert space, with test functions bounded by one and Lipschitz constant
at most one. LY17 on the imaginary axes implies
\[
 \boxed{\quad d_{\rm BL,E}(\mu_a,\gamma_a)\longrightarrow0.
 \quad}
 \tag{LY20}
\]
Here is the full subsequence argument. If LY20 failed, some sequence
of meshes would have the distance bounded below. Uniform tightness
would give a further sequence on which both laws converge weakly on
\(E\). For every finite real Schwartz family their limiting joint
characteristic functions agree by LY17. Schwartz tests contain a
countable dense subset of the test Hilbert space and hence determine
the Borel law on \(E\). The two limit laws are equal. The fact that
bounded-Lipschitz distance metrizes weak convergence contradicts the
chosen positive lower bound. The subsequences in this argument prove
LY20 on the original entire mesh set; none is substituted for that
conclusion.

## 6. Equivalent criteria and the exact non-Gaussian converse

Under LY1--LY4, the following statements are equivalent as \(a\to0\)
through the original mesh set:

1. \(d_a\to0\) for the single fixed positive probe \(g\).
2. Every fixed real Schwartz mixed moment has the same-mesh Wick
   approximation LY15, with odd moments zero.
3. Every finite real Schwartz source family has the entire-function
   approximation LY17, including all fixed source derivatives.
4. The whole-field comparison LY20 holds in the fixed space \(E\).
5. Every subsequential limiting field law is centered Gaussian,
   with its possibly degenerate covariance.

The forward implications through item 4 have just been proved.
Item 2 implies item 1 by taking four copies of \(g\), and item 3
implies item 2 by differentiation at zero. For item 4, uniform tightness
and identical limits of the two laws imply equality of all limiting
finite-source laws. Uniform higher moments from LY3 and the Gaussian
variance bound pass their fourth moments as well, giving item 1.
Every limit of \(\gamma_a\) is Gaussian: its finite covariance entries
are bounded, and a further finite-dimensional subsequence identifies
the limiting characteristic function as a centered Gaussian one.
Thus item 4 implies item 5. Conversely, if item 1 failed, tightness
would give a subsequential field law with a nonzero limiting fourth
deficit, since LY3 makes its fourth moments uniformly integrable.
Such a law is not Gaussian, contradicting item 5.

This reasoning also applies to any already given \(\mathcal S'\) law
limit of the original fields. Evaluation on fixed Schwartz functions
is continuous, and LY3 passes all their moments. In particular, for
every such limit \(\Phi\),
\[
 \boxed{\quad
 \Phi\text{ is non-Gaussian}
 \quad\Longleftrightarrow\quad
 3E[\Phi(g)^2]^2-E[\Phi(g)^4]>0
 \quad\text{for every fixed }g\in\mathcal S,\ g>0\text{ everywhere}.
 \quad}
 \tag{LY21}
\]
The quantifier can equivalently be “for one such \(g\)”. To justify
the nontrivial direction for a specified limit, apply the preceding
proof on its convergent mesh sequence. If its deficit on one such
\(g\) were zero, all fixed mixed moments and generating functions
would be Gaussian by LY15--LY17. They determine every joint law.
The strict positivity elsewhere follows by the same argument with
any other everywhere positive probe. No positive lower bound uniform
over the choice of probe is asserted.

If the additional covariance convergence
\(Q_a(f,h)\to Q(f,h)\) holds for every real Schwartz pair, tightness
and the same characterization identify a unique Gaussian limit under
items 1--4, in \(E\) and therefore in \(\mathcal S'\), with all fixed
mixed moments converging. The bound LY3 makes \(Q\) continuous.
Existence or uniqueness of that covariance limit is a separate input.

## 7. The actual history criterion and its inverse

Set \(q_a=a^3/|b_a|\). For the very same probe \(g\), let \(\nu_a\)
be SP14's proper source-pair terminal-history law,
\[
 \nu_a(x,y,dh)=\frac{b_a^2g(ax)g(ay)G(x,y)}{V_a}
                         \pi_{x\to y}(dh).
 \tag{LY22}
\]
Here \(V_a>0\) because \(b_a\ne0\), \(g>0\), and the diagonal
two-point terms are positive. Coincident endpoints have the empty
history. For a terminal history \(H\), write \(K_H\) for **all**
queried edges, including zero answers, and \(N_H=|K_H|\).
The deleted variance \(V_{a,K_H}\) is that of the actual fresh
free state with exactly those edges removed. It is not the conditional
spin variance of the original field given this parity history.

The proved SP21--SP22 identity and bound are
\[
 \begin{split}
 d_a&=3V_a E_{\nu_a}(V_a-V_{a,K_H})+\epsilon_a,\\
 0\le\epsilon_a&\le
 48\mathfrak M^3q_a^2W(g)^4
      +96\mathfrak M^2a^3W(g^2)W(g)^2=:r_a,\\
 0\le V_a-V_{a,K_H}&\le
       \min\{V_a,K_gq_a^2N_H\},\qquad
       K_g=2\beta_c\mathfrak M^2W(g)^2.
 \end{split}
 \tag{LY23}
\]
Their finite-to-infinite and moving-source conventions are retained.
In particular, no expectation of \(N_H\) is needed below.

Assume M0, \(q_a\to0\), and
\[
 q_a^2N_H\longrightarrow0
                      \quad\text{in probability under this }\nu_a.
 \tag{LY24}
\]
The bounded truncation in LY23 gives
\(E_{\nu_a}(V_a-V_{a,K_H})\to0\), while \(r_a\to0\).
Thus \(d_a\to0\), and **all five whole-field conclusions in Section 6
hold**. This is a sufficient Gaussian criterion on one fixed positive
probe's actual history law. It is stronger than SP's former conclusion
about only its four-point function. A lower bound on \(V_a\) is not
required for this implication.

Conversely, suppose the original fields have a non-Gaussian law limit
along the meshes under consideration, with M0. Let
\(d_g=3E[\Phi(g)^2]^2-E[\Phi(g)^4]\). By LY21 and moment passage,
\(d_a\to d_g>0\) and \(V_a\to V_g>0\). If \(q_a\to0\), LY23 gives
\[
 E_{\nu_a}(V_a-V_{a,K_H})\longrightarrow\frac{d_g}{3V_g}>0,
 \qquad
 E_{\nu_a}\left(1-\frac{V_{a,K_H}}{V_a}\right)
       \longrightarrow\frac{d_g}{3V_g^2}>0.
 \tag{LY25}
\]
The second assertion uses the now proved positive limiting variance;
there is no division by a merely bounded variance in the forward result.
For the full target in input/problem.md, M0 itself follows from its
required mixed-moment convergence applied twice to the fixed platform
\(\rho\). Thus the converse does not impose an additional moment
assumption on an eventual solution of that target.

For an explicit query consequence put \(C_g=\mathfrak M W(g)^2\)
and choose any fixed \(d_0\in(0,d_g)\). SP25--SP26 give, for every
sufficiently small mesh in that same set,
\[
 \nu_a\!\left(N_H>
        \frac{d_0}{12C_gK_g}\,q_a^{-2}\right)
        \ge\frac{d_0}{6C_g^2}>0.
 \tag{LY26}
\]
Indeed split the last line of LY23 at
\(q_a^2N_H=\eta=d_0/(12C_gK_g)\), use \(V_a\le C_g\), and take
\(r_a\le d_0/4\). The two controlled terms consume at most
\(d_0/2\); the remaining deficit yields the displayed probability.

In the original target \(b_a=c a^{3-\Delta}\),
\(c>0\), \(\Delta\in(1/2,1)\), one has
\[
 q_a=c^{-1}a^\Delta\to0,\qquad
 q_a^{-2}=c^2a^{-2\Delta},\qquad
 q_a^2N_H=c^{-2}a^{2\Delta-1}(aN_H).
 \tag{LY27}
\]
Therefore tightness of \(aN_H\) under this one positive probe's
\(\nu_a\) would force whole-field Gaussian approximation and would be
incompatible with a non-Gaussian target limit. This obstruction now
applies to every non-Gaussian field in the target moment class, without
adding a fourth-cumulant witness assumption. It supplies neither that
tightness nor the opposite positive-probability lower bound in the
actual critical model. A large query count alone is also not sufficient
for positive variance loss: LY23 only gives its upper bound.

## 8. Boundaries and failed shortcuts

- Scalar Lee--Yang is applied only to nonnegative weights. Signed
  source generating functions do not acquire that property by assertion;
  offset polarization and Schwartz truncation supply the actual bridge.
- The positive *four*-point kernel LY9 is sufficient. No pointwise
  higher-cumulant sign, CFT spectrum, exact exponent or full-mesh
  covariance convergence is borrowed.
- A compactly supported probe does not by this proof control tests
  arbitrarily far outside its positive region. The single-probe theorem
  uses an everywhere positive Schwartz probe. There is no bound of all
  Schwartz tests by a fixed Gaussian envelope; the order in LY14 is
  fixed cutoff, mesh limit, then cutoff removal.
- The Gaussian comparison covariance is exactly \(Q_a\), which may
  still vary with the mesh. Even a nonzero Gaussian comparison does not
  establish the normalized two-point kernel in the original problem.
- Uniform second moments in an infinite-dimensional Hilbert space do
  not alone give norm tightness. LY20 uses the actual compact embedding
  and the common compact images of \(E_0\) balls.
- HC's completion for fixed sources does not prove LY24 for moving
  sources. All zero queries remain in \(N_H\); replacing it by a
  shortest connecting path is an unproved change of experiment.
- The result does not give the signed retained-stress source Sobolev
  bound, a Ward identity, a trace improvement at scale dimension one,
  or special conformal covariance. Driving the actual variance loss to
  zero would instead remove the desired interaction.

No numerical simulation or algebraic checker was needed. The fresh
work consists of the offset polarization, cutoff and analytic transfer,
the common Gaussian-law comparison, and the exact history consequences.

## 9. Sources, exact read scopes, and provenance

The current ENTRY.md (429 LF), input/problem.md (18 LF),
input/README.md (23 LF), and the exact remote shared repository guide
(30 LF) were read in full at the displayed baseline before this batch's
research. No other unit was edited. This proof uses no new peer-unit
theorem from the parallel batch-14 screening.

| Source | Exact identity / actual reading | Operative use |
|---|---|---|
| [N75] C. M. Newman, *Inequalities for Ising Models and Field Theories which Obey the Lee-Yang Theorem*, Commun. Math. Phys. 41 (1975), 1--9, [primary article PDF](https://fig.if.usp.br/~marchett/rg/inequalities-ising-models-field-theories-which-obey-lee-yang-theorem_newman.pdf) | Extracted lines 0--415 read continuously, covering all nine printed pages and references; printed pages 2 and 5 additionally inspected as page images to check the product, cumulant coefficients and scalar-versus-mixed distinction. | Theorem 1, Proposition 2 and Theorem 3 supply the classical scalar class/product/classification. Theorems 8--10 verify its established field-theory context. No unproved conjecture following Theorem 8 is used. |
| [NW19] C. M. Newman and W. Wu, *Lee--Yang Property and Gaussian Multiplicative Chaos*, Commun. Math. Phys. 369 (2019), 153--170, [published primary text](https://link.springer.com/article/10.1007/s00220-019-03453-0) | Definition 6, Theorem 7, Proposition 13 and the bounded-variance part of its closure discussion were read in extracted lines 135--246. This is not a full-paper or full-Theorem-7-proof read. | Cross-check only. The stronger weak-closure theorem without an a priori variance bound is unnecessary here; the bounded fixed-mesh passages are proved in Section 2. |
| [M](moment-transfer.md) | Git blob 7bb8d3ce97680dc8e090ef863e077c9bf85d811e, 250 LF, read in full this batch. | Complete finite-current pairing proof, original-mesh M0/M9 transfer, nonsmooth envelopes, complex moments and exponentials. |
| [SP](source-pair-response.md) | Git blob eb56daf5ed8006712e83bbf71421c4c724e27535, 677 LF, read in full this batch in consecutive bounded chunks. | LY9 including coincidences; actual source-pair history, deleted variance, SP21--SP26 errors and probabilities. Its complete review e2d647a73b325e4c644873a479074b35169c437a was read in batch 13 and is not relabeled a fresh batch-14 review. |
| [PV](pair-variance-response.md) | Git blob 807e8fa8058b9da3152dc79d784a43db37d0f03b; lines 78--400 freshly read earlier in this batch. | Context for the normalized loss in LY25; the proof here uses the displayed SP identity directly. No growing family of coupling derivatives is inferred. |
| [DS](deletion-stability-response.md) | Git blob 385dd89ce08b8d9b6d0e52e757bdeb5e6dc7e353; lines 360--520 read continuously, including the full DS24--DS29 evaluation and Hilbert-field construction. | The common \(E_0\) realization and norm bound; its short operative proof is retained in Section 5. |
| [GR](growing-record-response.md) | Git blob 75b44311087ec70d8d6ec4f0d5882753c84add7c; lines 50--180 read continuously, including full GR3--GR8 spaces and compactness proof. Its review e4b09acdb945117a22c80c9b9b726c7a364b1432, lines 70--160, was also read. | Only the deterministic spaces and common compact embedding. No spin-record assumption is substituted for an auxiliary parity history. |

The root author contributed to SP16--SP17 in batch 13; that role is
substantive collaboration, not an independent SP review. The present
manuscript's new proof has been developed by root. Its assigned complete
nonauthor reviewer has not contributed its derivation. Mathematical
review and author readback are to be recorded against the exact freeze,
separately from this source audit.
