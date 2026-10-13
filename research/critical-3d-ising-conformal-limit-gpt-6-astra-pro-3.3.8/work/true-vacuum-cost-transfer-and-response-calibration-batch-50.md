# True vacuum cost transfer, joint moments and a response calibration

**Unit:** Ising 3.3.8. **Batch:** 50. **Date:** 2026-10-13 UTC.
**Mathematical authors:** `/root` and `/root/global_resume`.
**Status:** complete author candidate; new nonauthor review pending.
The original non-Gaussian conformal-limit problem remains **OPEN**.

The actual geometric parity-repair certificate is a lower bound on
retained response. This batch quantifies its interaction with the
lower FK source square and resolves a specific converse question in
the larger class of finite inhomogeneous ferromagnets.

First, the rooted full-FK exponential estimate of RE49 transfers to
the true vacuum label and fresh deleted FK experiment. Summing with
the original source gives an automatic finite source-square budget.
Second, tilting the actual ordered coupling by its geometric cost
bounds both the square cost and the source-square-weighted cost by
a continuous modulus of its true mean. A positive weighted witness
would therefore force positive true response, with its premise stated.
Third, an explicit complete-leaf/strong-ghost family has vanishing
true mean repair cost and positive true retained response. It excludes
a graph-uniform converse modulus, while leaving the original critical
nearest-neighbor model and its actual history law undecided.

The main source contracts are [GR42](geometric-parity-repair-response-batch-42.md),
[VB44](vacuum-repair-integrability-batch-44.md), and
[RE49](rooted-fk-exponential-and-exterior-response-budget-batch-49.md).
The finite inhomogeneous law used in the calibration is derived
explicitly below. No change of vacuum prior, fresh FK law, source
normalizer or original history is hidden in an auxiliary tilt.

## 1. The actual vacuum experiment

Let E be a finite free homogeneous ferromagnetic graph, or the original
critical free cubic lattice. Fix a finite K subset E, set H=E\K and
retain every vertex. Let w>=0 be nonzero and summable, X=sum w sigma,
V=mu_E X^2, and F_E(u)=mu_E(sigma_u X). For a graph D let M_D(u)
be the source mass of its open cluster of u and S_D=sum_C M_D(C)^2.

The exact laws are the GR4 laws, with t=tanh(beta):
\[
 I_A=1_{\{\text{each H cluster contains an even number of A marks}\}},
 \quad g_A=\varphi_H I_A,\quad
 Z_K=\sum_{B\subset K}t^{|B|}g_{\partial B},\quad
 q_K(B)=\frac{t^{|B|}g_{\partial B}}{Z_K}.
 \tag{VC1}
\]
Set Q_K=q_K tensor phi_H. Its fresh lower configuration is independent
of its label B. The actual mixture of the conditional upper laws is
\[
 \sum_B q_K(B)\varphi_H(\,\cdot\mid I_{\partial B}=1)
       =\psi_K=\operatorname{Law}_{\varphi_E}(\omega|_H).
 \tag{VC2}
\]
Only positive-q labels are conditioned. Infeasible labels have q=0.
Throughout sections 1--8 the actual response is
R_K=psi_K S_H-phi_H S_H, with 0<=R_K<=V by GR5.
The real geometric cost is precisely GR7,
\[
 G_K(B,\omega)=\inf_{\substack{F\subset H\text{ finite}\\\partial F=\partial B}}
              [S_H(\omega\cup F)-S_H(\omega)],
 \tag{VC3}
\]
with the existing zero convention for infeasible labels. It is not
an endpoint-only matching cost, a sampled optimal-path law, or the
entire response R_K. All normalizers and the source stay unchanged.

## 2. Rooted transfer before any root normalization

For each positive-q label use GR13--17's actual ordered coupling
omega^-<=omega^+, whose marginals are phi_H and phi_H(.|I_partialB).
GR10 and the finite parity witness give
\[
 0\le G_K(B,\omega^-)\le S_H(\omega^+)-S_H(\omega^-),\qquad
 M_H(u,\omega^-)\le M_H(u,\omega^+).
 \tag{VC4}
\]
For any nonnegative increasing function f on [0,infinity), pointwise
VC4, followed by the complete q mixture and then by restricting the
actual full phi_E sample, gives
\[
 E_{Q_K}[M_H(u)f(G_K/V)]
 \le\psi_K[M_H(u)f(S_H/V)]
 \le\varphi_E[M_E(u)f(S_E/V)].
 \tag{VC5}
\]
No larger-law comparison is made for the lower configuration alone.
The upper H marginal becomes psi_K only after the actual q sum.
The second inequality is pointwise on a full configuration, because
both root mass and source square increase when clusters merge.

The same proof applies to unbounded f by increasing bounded truncation.
In infinite volume the ordered marginals and pointwise witness are
already established at each fixed K and source by GR/VB; no limit of
finite-box repair infima is introduced. No exponential moment of |K|
appears. If F_E(u)=0, all relevant rooted quantities are zero.

The adopted RE9 statement is
\[
 \varphi_E[M_E(u)e^{sS_E/V}]
       \le F_E(u)(1-2s)^{-3/2},\qquad0\le s<1/2.
\]
Take f(y)=exp(sy)-1 and subtract its exact first moment. The
result is the quantitative rooted defect bound
\[
 \boxed{\quad
 E_{Q_K}\left[M_H(u)(e^{sG_K/V}-1)\right]
       \le F_E(u)\big[(1-2s)^{-3/2}-1\big],\quad 0\le s<1/2.
 \quad}
 \tag{VC6}
\]
Here the subtraction is legitimate: RE9 has the exact constant
phi_E M_E(u)=F_E(u) at zero. No derivative of a mere Laplace
inequality is used beyond a nonnegative difference at zero.

The fresh lower marginal has the different exact first moment
F_H(u)=phi_H M_H(u)<=F_E(u). Hence
\[
 E_{Q_K}[M_H(u)e^{sG_K/V}]
 \le F_H(u)+F_E(u)\big[(1-2s)^{-3/2}-1\big].
 \tag{VC7}
\]
In particular normalizing the rooted lower law by F_H(u), when it
is positive, would retain a possibly large F_E(u)/F_H(u) factor.
It is not a uniform probability comparison without that factor.

## 3. A rare-event bound for the real label and lower geometry

For any measurable 0<=chi(B,omega)<=1, fix F_E(u)>0 and let
\[
 p=\frac{E_{Q_K}[M_H(u)\chi]}{F_E(u)}\in[0,F_H(u)/F_E(u)].
 \tag{VC8}
\]
This is the mass of an explicitly specified subprobability measure,
not the ordinary Q_K probability. If p=0 every weighted cost below
is zero. Otherwise M_H(u)chi/(F_E(u)p) times Q_K is a probability.
Jensen and VC7 at s=1/4 give
\[
 \boxed{\quad
 \frac{E_{Q_K}[M_H(u)(G_K/V)\chi]}{F_E(u)}
 \le4p\log\frac{2\sqrt2}{p}.
 \quad}
 \tag{VC9}
\]
The exact numerator inside Jensen is bounded by
F_H/F_E+2sqrt(2)-1<=2sqrt(2). Keeping this smaller value is
also valid. The logarithm has a positive argument. The chi selector
may depend on the real label and the fresh lower geometry because
the exponential upper bound is taken before discarding chi.
There is no selection of a new q law.

In particular the case chi=1 gives a bound of order
F_H(u) log(F_E(u)/F_H(u)) for E[M_H(u)G_K/V] when
F_H/F_E becomes small. This statement does not bound the unweighted
mean of G_K or the response R_K by that ratio.

## 4. The source-square version has an automatic finite budget

Sum VC6 against the original w_u. Nonnegative summation and
sum_u w_u M_D(u)=S_D give
\[
 E_{Q_K}\left[\frac{S_H}{V}(e^{sG_K/V}-1)\right]
          \le(1-2s)^{-3/2}-1.
 \tag{VC10}
\]
Its exact rooted submass is V_H/V, where V_H=phi_H S_H. For the
unchanged original proper history prior nu_w, average first over
the actual q_{K_h} and fresh phi_{H_h}, then over nu_w. Write
\[
 Q(dh,dB,d\omega)=\nu_w(dh)q_{K_h}(dB)\varphi_{H_h}(d\omega),
 \qquad p_0=\frac{E_{\nu_w}V_{H_h}}V\le1.
 \tag{VC11}
\]
Here nu_w is exactly GR24's law
nu_w(x,y,h)=w_x w_y G_E(x,y) pi_{x->y}(h)/V, with its proper
first-pair kernel, every zero query and genuine empty diagonal
history. Its existing completion theorem makes K_h finite almost
surely; no resampling or new completion theorem is introduced.
The constant V remains the original full variance and nu_w is never
regenerated. Tonelli and VC10 give the same exponential defect bound
for Q. For any measurable selector chi on this true three-level law,
put p=E_Q[(S_H/V)chi]<=p_0. The same normalized-tilt Jensen argument
proves
\[
 E_Q\left[\frac{S_HG_K}{V^2}\chi\right]
            \le4p\log\frac{2\sqrt2}{p},
 \qquad p=0\text{ interpreted as zero}.
 \tag{VC12}
\]
No integrability of |K_h| or of a chosen vertex count is needed.
This automatic normalization uses the actual source w itself; a
general history-dependent root weighting would require its stated
original full-field budget to be finite.

There is also a simple bound with a smaller universal constant.
In VC4 write x=S_H(omega^-), y=S_H(omega^+). Then
xG_K<=x(y-x)<=y^2/4. The upper mixture and VB10--11's actual
second-moment bound for the full source square yield
\[
 E_Q\frac{S_HG_K}{V^2}
 \le\frac{\varphi_E S_E^2}{4V^2}\le\frac34.
 \tag{VC13}
\]
Thus VC12 can always be intersected with the upper bound 3/4.
The product on its left is rooted by S_H and is a different
observable from the unweighted geometric certificate of GR/VB.

All these estimates hold at each fixed real Gaussian scale using
its original variance normalization. Limits through all real scales
may be taken only under an explicitly established hypothesis such
as the displayed p tending to zero. None is supplied here merely
by counting parity marks or proving positivity of an unweighted cost.

## 5. The ordered enlargement for the joint cost

Continue with the same source, full V and actual Q_K from section 1.
The following x and y are now divided by V, in contrast to the
temporary unnormalized variables used to prove VC13.

For each positive-q label, use any actual ordered coupling from
GR13--17, with lower marginal phi_H and upper marginal
phi_H(.|I_partialB=1). On this enlarged probability space put
\[
 x=S_H(\omega^-)/V,\qquad y=S_H(\omega^+)/V,
 \qquad z=G(B,\omega^-)/V,\qquad d=y-x.
 \tag{VC14}
\]
The GR pointwise finite parity witness gives
\[
 0\le z\le d=y-x,\qquad x\ge0,\qquad y\ge x.
 \tag{VC15}
\]
Only z and x in this display are observables of the unchanged
physical Q_K experiment. The auxiliary upper configuration does
not define a replacement vacuum label law or a new lower marginal.

After the complete actual q sum, the upper marginal is precisely
psi_K, the full phi_E configuration restricted to H. Consequently
\[
 E d=R_K/V,
 \qquad E f(y)\le E_{\varphi_E} f(S_E/V)
       \quad\text{for every nonnegative increasing }f.
 \tag{VC16}
\]
The second comparison uses the pointwise refinement S_H<=S_E
on that same full configuration after identifying its actual law.
It is not a comparison obtained by changing one favored label.

These statements may also be averaged over the unchanged original
proper history law nu_w. Use its finite K_h, all original zero
queries and the genuine diagonal history. There are only countably
many finite edge sets and finite labels, so ordered couplings can
be chosen once for each pair and combined into a measurable kernel.
No moment of |K_h| is required. In that case Q means the original
nu_w(dh) q_Kh(dB) phi_Hh(domega^-) and
\[
 r=E d=E_{\nu_w}R_{K_h}/V\in[0,1].
 \tag{VC17}
\]
The fixed-K case is the same statement with a point-mass history.
The physical quantities retain the same fixed full V in either case.

## 6. A full-source exponential budget for the auxiliary upper square

Sum the new rooted theorem RE9 against the original source w_u.
Tonelli applies, and the exact identities
sum_u w_u M_E(u)=S_E and sum_u w_u F_E(u)=V give
\[
 E_{\varphi_E}\left[(S_E/V)e^{sS_E/V}\right]
       \le M_3(s):=(1-2s)^{-3/2},\qquad0\le s<1/2.
 \tag{VC18}
\]
This is derived from the proved rooted inequality. It does not
differentiate a one-sided Laplace bound coefficient by coefficient.
It is an estimate on the actual full FK law with its full variance.

The function a exp(sa) is nonnegative and increasing on a>=0.
VC16, before and after the history average, therefore gives
\[
 E[y e^{sy}]\le M_3(s),\qquad0\le s<1/2.
 \tag{VC19}
\]
At s=0 the sharper bound E y<=1 follows from VC16. The older VB
source-square second-moment bound also gives E y^2<=3. Fixed-source
infinite-free passages have already been established in GR/VB/RE;
this argument takes no limit of finite-box repair infima and no
physical-scale limit inside those passages.

## 7. Localized mean cost controls a joint second moment

Let 0<=chi<=1 be any measurable selector on the original Q space.
It can depend on the actual history, vacuum label and fresh lower
configuration. Set
\[
 \gamma_\chi=E_Q[z\chi],\qquad0\le\gamma_\chi\le r\le1.
 \tag{VC20}
\]
If gamma_chi=0, z chi=0 almost surely, so all the joint weighted
quantities below vanish. Otherwise the density z chi/gamma_chi
defines a probability on the ordered enlargement. Its exponential
moment in y satisfies, using chi<=1 and z<=y,
\[
 E_{(z\chi/\gamma_\chi)\widetilde Q}e^{sy}
       =\frac{E[z\chi e^{sy}]}{\gamma_\chi}
       \le\frac{M_3(s)}{\gamma_\chi},\qquad0<s<1/2.
 \tag{VC21}
\]
Jensen for this explicitly normalized probability gives
\[
 E[z\chi y]
       \le\frac{\gamma_\chi}{s}
                  \log\frac{M_3(s)}{\gamma_\chi}.
 \tag{VC22}
\]
The positive exponential moment pays the needed integrability. Since
x+z<=y, the following joint estimate now concerns only the original
Q variables:
\[
 \boxed{\quad
 E_Q\left[\chi\left((G/V)^2+S_HG/V^2\right)\right]
 \le\inf_{0<s<1/2}\frac{\gamma_\chi}{s}
                        \log\frac{M_3(s)}{\gamma_\chi}
 \le\Omega(\gamma_\chi),\quad
 \Omega(a)=4a\log(2\sqrt2/a),\quad\Omega(0)=0.
 \quad}
 \tag{VC23}
\]
The final value uses s=1/4. The first bound also holds at gamma_chi=0
with its zero convention. It is legitimate for soft selectors, not
only indicators. The upper configuration was integrated out after
the pointwise estimate; it never changed the true mean gamma_chi.

For 0<a<=1, Omega'(a)=4(log(2sqrt(2)/a)-1)>0. It is continuous
at zero, so VC20 also gives the sometimes weaker response bound
\[
 E_Q\left[\chi\left((G/V)^2+S_HG/V^2\right)\right]
       \le\Omega(\gamma_\chi)\le\Omega(r).
 \tag{VC24}
\]
Thus small true geometric mean cost controls the square cost and
the lower-source-weighted cost with a quantitative modulus. This
does not infer a small mean response r from a small gamma_chi.

For comparison, apply the same density argument with d in place
of z and chi=1. Since d<=y, E d=r and d^2+xd=dy, one obtains
\[
 E[d^2+xd]\le\Omega(r).
 \tag{VC25}
\]
It is uniform over the actual ordered couplings. The random d is
their source-square increment, with mean exactly r. It is not
identified with the minimal geometric cost z.

## 8. Combine the two exact submasses without reversing an implication

The rooted transfer in sections 2--4 also gives, for
p_chi=E_Q[(S_H/V)chi]<=E_nu V_H/V<=1,
\[
 E_Q[S_HG\chi/V^2]
       \le\min\{3/4,\Omega(p_\chi),\Omega(\gamma_\chi)\}.
 \tag{VC26}
\]
Here p_chi and gamma_chi are two explicitly defined submasses under
the same true Q experiment. Neither is silently called its ordinary
event probability. The universal 3/4 uses the pointwise inequality
xz<=x(y-x)<=y^2/4 and E y^2<=3. The p_chi term comes from VC12;
the gamma_chi term follows from VC23. Each term pays its own weight.

Because Omega is strictly increasing on [0,1], a separately proved
lower bound E_Q[S_HG chi/V^2]>=delta>0 forces
\[
 p_\chi\ge\Omega^{-1}(\delta),\qquad
 \gamma_\chi\ge\Omega^{-1}(\delta),\qquad
 r\ge\Omega^{-1}(\delta)>0.
 \tag{VC27}
\]
The inverse is unambiguous: delta<=3/4<Omega(1). This converts a
positive weighted-cost witness into a positive true mean cost and
response. The positive weighted-cost witness remains unproved.
It is not obtained by showing G>0 with probability tending to one.

For every real N>0, the original Gaussian source is
g_N(x)=exp(-|x|_2^2/N^2), A_N^2=sum_{x,y}g_N(x)g_N(y)G_E(x,y),
w_N=g_N/A_N, with V_E(w_N)=1. Use its unchanged nu_{w_N}.
All these bounds hold at each such N before taking limits.
Gamma_chi,N->0 implies the two
nonnegative joint costs in VC23 tend to zero through all real N.
A uniform positive weighted-cost lower bound would conversely give
the positive original-history response lower bound in VC27 at all
those scales. No such uniform premise, lower-tail control on S_H,
or original-history geometry is supplied by this calculation.

## 9. A finite family separating geometric cost from response

The remaining construction has varying finite graphs and couplings.
It uses its explicitly derived law below; it is not placed under
the original Gaussian history or the original critical cubic model.

Fix a number c with 1/2<c<1. For each integer n>=2, let the vertex
set be {1,...,n,g}. Let H_n contain every leaf-leaf edge and no edge
incident to g. Let K_n consist of all n ghost-leaf spokes, and set
E_n=H_n disjoint-union K_n. The Ising couplings and source are
\[
 J_e=c/n\quad(e\in H_n),\qquad J_e=\log n\quad(e\in K_n),
 \qquad w_i=1/n\ (1\le i\le n),\quad w_g=0.
 \tag{VC28}
\]
All couplings are finite and strictly positive for every n. Every
Ising and q=2 FK measure below has free boundary and zero field.
Write X=sum_i sigma_i/n, V_n=mu_E X^2, and V_H,n=mu_H X^2.
For an H-configuration omega put
\[
 S_H(\omega)=\sum_{C\in\mathcal C_H(\omega)}m_C^2,
 \qquad m_C=\sum_{i\in C}w_i=|C\cap\{1,\ldots,n\}|/n.
 \tag{VC29}
\]
The isolated ghost has mass zero. Thus 0<=S_H<=1, and the ES
coloring identity gives phi_H S_H=V_H,n. Let psi_n be the marginal
of full phi_E on the edges H_n. The actual retained response is
\[
 R_n=\psi_n S_H-\varphi_{H_n}S_H.
 \tag{VC30}
\]
These definitions keep the full variance and retained observable
distinct; replacing the latter by full-E connectivity would change
the response being tested.

## 10. Weighted-coupling vacuum identity, derived in this finite setting

The original homogeneous t^{|B|} notation cannot be transplanted
without adjustment. For a finite graph D with couplings J_e>=0 set
t_e=tanh J_e, t(F)=product_{e in F}t_e, and
\[
 Z_D^A=\sum_{F\subseteq D:\,\partial F=A}t(F),
 \qquad g_A^D=\mu_D(\sigma_A)=Z_D^A/Z_D^\varnothing.
 \tag{VC31}
\]
The second equality follows by expanding each factor
exp(J_e sigma_i sigma_j)=cosh(J_e)(1+t_e sigma_i sigma_j)
and summing the spins; only the specified parity sector survives.
For E=H disjoint-union K, expansion of the K factors gives the
strictly positive normalizer
\[
 \mathcal Z_K=\sum_{B\subseteq K}t(B)g^H_{\partial B}
       =Z_E^\varnothing/Z_H^\varnothing\ge1.
 \tag{VC32}
\]
Let I_A(omega) say that every H-open cluster meets A in even parity.
Conditional ES cluster coloring gives E(sigma_A|omega)=I_A(omega)
and hence phi_H I_A=g_A^H. More generally, for every bounded FK
observable f on H, the full retained marginal obeys
\[
 \psi_K f
 =\frac{1}{\mathcal Z_K}
       \sum_{B\subseteq K}t(B)\varphi_H[f I_{\partial B}]
 =\sum_{B:q_K(B)>0}q_K(B)
                 \varphi_H(f\mid I_{\partial B}=1),
 \qquad q_K(B)=\frac{t(B)g^H_{\partial B}}{\mathcal Z_K}.
 \tag{VC33}
\]
Indeed, reweight the ES joint law on H by the K spin-interaction
factor. Its spin marginal becomes mu_E; conditional on those spins,
the H bonds keep their usual independent ES probabilities, which
are exactly their conditional law in full ES. The common product
of cosh(J_e), e in K, cancels. Expanding the remaining product and
then coloring the H clusters yields VC33. This derivation both
identifies the actual upper marginal and supplies the correct
inhomogeneous vacuum label law. It introduces no synthetic q prior.

For the present family, t(B)=t_{K,n}^{|B|}, with
t_{K,n}=tanh(log n). If |B| is odd, the ghost belongs to partial B;
its independent isolated H spin makes g^H_{partial B}=0. If |B|
is even, partial B is precisely the corresponding even set of
leaves. Its correlation is positive: pair those leaves by H edges
to produce a positive term in VC31. Consequently
\[
 q_{K_n}(B)>0\quad\Longleftrightarrow\quad |B|\text{ is even}.
 \tag{VC34}
\]
Let Q_n=q_{K_n} tensor phi_H be the actual product experiment:
the chosen vacuum label and the fresh lower H FK sample are independent.
For its supported A=partial B, define the genuine geometric cost
\[
 G_A(\omega)=\min_{F\subseteq H_n:\,\partial F=A}
       \{S_H(\omega\cup F)-S_H(\omega)\}.
 \tag{VC35}
\]
The minimum exists because the finite H graph connects all marked
leaves. This is the same parity-repair observable as GR7, here defined
directly in the finite model. VC33 is its actual law contract.

## 11. A complete internal-path repair costs at most the lower square

Fix an H-open configuration and a supported even leaf set A.
For each open cluster meeting A in even parity, pair all its A
vertices and join each pair by an already-open finite path. For
each open cluster meeting A in odd parity, choose one of its A
vertices as a representative, and pair/join the remaining A
vertices internally in the same way. There are an even number of
odd clusters because |A| is even. Pair these odd clusters, and for
each pair insert the single complete-H edge between their chosen
representatives.

Take the symmetric difference of all these path and edge sets.
The resulting finite F has boundary exactly A: each internal pair
contributes its two endpoints, and each remaining representative
is the endpoint of precisely one crossing edge. Internal overlaps
cancel modulo two and do not create an unwanted boundary. All
internal edges were already open; crossing edges lie between
distinct original clusters and join only disjoint pairs. Thus the
source-square increment is exactly 2 sum_{paired C,D}m_C m_D, and
\[
 0\le G_A(\omega)
 \le 2\sum_{\{C,D\}\text{ paired}}m_Cm_D
 \le\sum_{C:\,|C\cap A|\text{ odd}}m_C^2
 \le S_H(\omega).
 \tag{VC36}
\]
The middle inequality is 2ab<=a^2+b^2, with each odd cluster used
once. Merely connecting odd clusters without the internal paths
would not prove partial F=A; the construction above pays that point.
It also covers A empty, with F empty. Averaging the actual Q_n gives
\[
 0\le E_{Q_n}G\le V_{H,n}.
 \tag{VC37}
\]
No feature of the label probabilities other than their exact
support was discarded, and no q-conditioning was imposed.
For every n>=2 this mean is strictly positive: a label consisting
of two spokes has positive q, and the empty lower H configuration
has positive phi_H probability. For those two marked leaves and
that configuration, the cost is exactly 2/n^2. A single joining
edge attains it, and every parity repair must connect the two odd
vertices in one component. Thus the sequence approaches zero
through positive arguments when excluding a uniform modulus below.

## 12. An elementary high-temperature bound for the lower variance

For i!=j in a finite ferromagnetic graph, each edge set F with
partial F={i,j} contains a simple i-to-j path. Choose one by a
fixed deterministic rule and remove its edges. The remainder is
an even edge set in H minus that path. Grouping by the selected
path is injective into the pairs (path, even remainder), so the
nonnegative HT weights imply
\[
 \mu_H(\sigma_i\sigma_j)
 \le\sum_{\gamma:i\to j\text{ simple}}
       t(\gamma)\frac{Z_{H\setminus\gamma}^\varnothing}
                         {Z_H^\varnothing}
 \le\sum_{\gamma:i\to j\text{ simple}}t(\gamma).
 \tag{VC38}
\]
The final partition comparison follows by including each even
edge set of H minus gamma among those of H; no correlation
inequality or outside high-temperature theorem is needed here.
For H_n put t_n=tanh(c/n)<c/n. The number of oriented simple
paths of length ell starting from a fixed leaf is at most
(n-1)^ell. Include the length-zero term for j=i. Then
\[
 \sum_{j=1}^n\mu_H(\sigma_i\sigma_j)
 \le\sum_{\ell\ge0}[(n-1)t_n]^\ell
 \le\frac1{1-c},\qquad
 V_{H,n}\le\frac1{n(1-c)}.
 \tag{VC39}
\]
This yields an explicit paid bound in VC37 rather than a named
high-temperature criterion whose constants or hypotheses are unstated.

## 13. Strong ghost alignment and the actual upper H marginal

In full mu_E, conditional on all spins except sigma_i, the field
at leaf i has sigma_g-aligned component at least log n-c. Therefore
\[
 \mu_E(\sigma_i\ne\sigma_g\mid\sigma_{v},v\ne i)
 \le e^{-2\log n+2c}=e^{2c}/n^2.
 \tag{VC40}
\]
Let A_n be the event that all leaves agree with the ghost. A union
bound and X^2<=1, with X^2=1 on A_n, give
\[
 a_n:=\mu_E(A_n)\ge1-e^{2c}/n,
 \qquad1-e^{2c}/n\le V_n\le1,
 \qquad V_n\longrightarrow1.
 \tag{VC41}
\]
On A_n, every pair of leaf spins agrees. Conditional ES sampling
then makes all H edges independent, each with probability
p_n=1-exp(-2c/n). This conditional edge law is the same for the
two possible aligned signs, so conditioning only on A_n also
has this iid law. Consequently, for a probability eta_n,
\[
 \psi_n=a_n\,\operatorname{Bern}(p_n)^{\otimes H_n}
                     +(1-a_n)\eta_n,
 \qquad
 \|\psi_n-\operatorname{Bern}(p_n)^{\otimes H_n}\|_{\rm TV}
                     \le e^{2c}/n.
 \tag{VC42}
\]
For a [0,1]-valued observable, in particular S_H, the discrepancy
of expectations is at most the same bound. This is a statement
about the actual upper marginal identified independently in VC33.

## 14. The one external input and its explicit application

The adopted primary reference is B. Bollobas, S. Janson and O. Riordan,
*The phase transition in inhomogeneous random graphs*,
[arXiv:math/0504589v3](https://arxiv.org/abs/math/0504589v3),
20 June 2006; journal Random Structures and Algorithms 31 (2007), 3--122,
DOI [10.1002/rsa.20168](https://doi.org/10.1002/rsa.20168).
The operative results are Theorems 3.1 and 3.6, with Remark 2.4 and
Example 4.1. This is a primary theorem source for the classical
Erdos--Renyi conclusion; no novelty is claimed for that conclusion.

On a singleton type space, take the sequence of spatially constant kernels
kappa_n=n(1-exp(-2c/n)) with limit kappa=2c>1. It is graphical:
kappa_n tends to 2c and the expected edge count divided by n tends
to c; continuity and integrability are automatic. The limit is
irreducible. Equivalently, use the exponential probability version
of Remark 2.4 directly. The cited theorems give
\[
 C_1/n\longrightarrow\rho(2c)>0,\qquad C_2/n\longrightarrow0
 \quad\text{in probability},\qquad
 \rho=1-e^{-2c\rho}.
 \tag{VC43}
\]
Here C_1>=C_2>=... are component orders in the independent leaf
graph, and rho is its positive solution. To convert this external
component assertion into the particular source observable, use
\[
 0\le S_H-(C_1/n)^2
    =\sum_{j\ge2}(C_j/n)^2
    \le (C_2/n)\sum_{j\ge2}C_j/n
    \le C_2/n.
 \tag{VC44}
\]
Thus S_H tends to rho(2c)^2 in probability in that independent
graph. Since 0<=S_H<=1, its expectation has the same limit.
Together with VC39 and VC42 this proves
\[
 \psi_n S_H\longrightarrow\rho(2c)^2,
 \qquad R_n\longrightarrow\rho(2c)^2>0,
 \qquad
 \frac{E_{Q_n}G}{V_n}\longrightarrow0,
 \quad\frac{R_n}{V_n}\longrightarrow\rho(2c)^2>0.
 \tag{VC45}
\]
In particular, no graph-uniform modulus f(a) tending to zero as
a tends to zero can bound R/V by f(E_Q G/V) over all finite
inhomogeneous ferromagnets, their finite K and nonnegative sources.
This is exactly the converse excluded by the construction. It
does not exclude additional geometric or original-history inputs
that apply only to the critical nearest-neighbor cubic model.

## 15. Sources, contributions and remaining physical requirements

GR42 supplies the exact q mixture, geometric cost, actual conditional
ordered couplings, infinite-free finite parity witnesses and original
proper-history contract. VB44 supplies the full source-square second
moment and earlier unweighted exponential method. RE49 supplies the
new rooted exponential estimate. The uses of those sources keep their
nonnegative summable-source and fixed-source free-limit hypotheses.
The first-pair critical completion theorem is adopted through GR's
explicit contract; no new complete peer proof or peer review is claimed.

Root formed the rooted transfer and the joint cost-weighted Jensen
argument, and proposed the finite graph/ghost separation mechanism
and elementary HT variance estimate. Global_resume checked the whole
RC and JM deductions, completed the internal-path parity construction,
derived the finite inhomogeneous insertion law, read the operative
primary random-graph theorem and wrote its precise application.
Global_resume is the sole integrating editor. These are coauthor
contributions; the complete combined object requires a new nonauthor
review. Scratch acceptances do not substitute for that assessment.

The primary giant-component input, its exact hypotheses and citation
are given in section 14. Prior repository records already credit
mean-field/Curie--Weiss calibration methods; no first use of that
method or new random-graph theorem is claimed here. The new calibration
compares the actual geometric repair cost with the actual retained
response. It is outside the fixed critical cubic-lattice setting.
Detailed versions and actual reading scopes are recorded in the
[formation](../msg/formation-true-vacuum-cost-transfer-and-response-calibration-batch-50.md).

All displayed deductions are analytic; no simulation, numerical
model enumeration, CAS or executable theorem checker is a premise.
The positive original-history weighted-cost witness remains unpaid.
The original full target still requires a fixed pure-power constant
and exponent, convergence through all real meshes of the field and
all real Schwartz mixed moments, non-Gaussianity, complete OS and
clustering properties, separated smoothness and full finite-image
Mobius covariance. Neither the upper estimates nor the finite
inhomogeneous calibration supply these conclusions.
