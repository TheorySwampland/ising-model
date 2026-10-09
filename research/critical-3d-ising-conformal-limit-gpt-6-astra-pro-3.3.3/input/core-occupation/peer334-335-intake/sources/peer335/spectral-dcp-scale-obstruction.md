# DCP compatibility, genuine axial records, and the remaining scale gap

Scratch supplement to the frozen `batch23-scale-frontier.md` (SF), authored
by response_frontier22. Parent/root proposed the stronger amplitudes and
the adjacent-mass compatibility mechanism after identifying missing actual
two-point inputs. The frozen SF bytes are unchanged. This supplement is
an author-completed analytic draft, not an independently reviewed result.

## 1. Correction of the old scope and precise replacement result

The frozen SF covariance does not satisfy all known necessary two-point
conditions of the original Ising problem. In particular it violates both
the Duminil-Copin--Panis pointwise lower inequality and the already proved
peer-333 logarithmic lower bound for the bubble. The statement in SF that
the remaining relation is "precisely the joint two-/four-point structure"
is therefore too strong. It must not be used in a report or publication as
an exclusion of further pure two-point input. Section 3 below proves the
two concrete failures, rather than merely listing possible limitations.

The stronger construction in this supplement has the same fixed lattice
resolvents and continuous background, but replaces a_n=exp(-T_n) by
a_n=exp(-T_n/2). It retains the positive Laplace/Fourier, reflection-positive,
MMS, infrared, and actual Gaussian-source package proved in SF. In addition,
we prove directly the two-point conclusions of BOTH of the following
critical DCP inequalities for this covariance:

\[
 g(r)\left[\chi_{4r}+r\sum_{k=0}^{4r}(k+2)g(k)\right]\ge c>0,
 \qquad r\in\mathbb N,
 \tag{DC1}
\]

and, with theta_r(x)=(2r-x_1,x_2,x_3),

\[
 \sum_{\substack{x,y\in[-r,r]^3\cap\mathbb Z^3\\y\sim x}}
 [G(x)-G(\theta_r x)]\,G(y-\theta_r y)\ge c>0.
 \tag{DC2}
\]

Here g(k)=G(ke_1), chi_s=sum_{|x|_infinity<=s}G(x). A fixed positive
inverse-temperature prefactor can be absorbed in c; the example is not
assigned an Ising critical temperature. These are the shapes of DCP
Theorem 1.3, (1.13), and Theorem 1.2, (1.12), at a fixed critical state.
We do not claim their near-critical family, sharp-length definition, or
finite-volume current proof for the example. DC2 is proved here by a
heat-kernel gradient lower bound, not inferred backwards from DC1.

Both the cube bubble and the Gaussian bubble satisfy the stronger conclusion

\[
 \frac{\mathcal B_R}{\log R}\longrightarrow\infty,
 \qquad \frac{B_R^{\rm G}}{\log R}\longrightarrow\infty,
 \tag{DC3}
\]

where Bcal_R=sum_{|x|_infinity<=R}G(x)^2 and
B_R^G=sum_x exp(-|x|^2/(2R^2))G(x)^2. In particular the peer-333
Hardy lower bound Bcal_R>=c log(2+R) and DCP's weaker squared-bubble
bound are respected. This does not claim that Hardy's actual-Ising
theorem or DCP's current argument is a new result of this supplement.

The axial H(r)=(r+1)^{3/2}g(r) is now unbounded. We use its genuine
running maximum, not the old bounded-H threshold rule. For every fixed
C_rec>=1, all sufficiently large C_rec-quasirecords lie in bands

\[
 \tfrac43 T_n-O(1)\le\log r\le2T_n+O(1),\qquad T_n=3^n.
 \tag{DC4}
\]

There are infinitely many strict running records, so the exact original
unbounded-H SQ selection exists with C_rec=1. The constants in DC4 may
depend on the fixed C_rec, never on n. After the original floor(r/16)
conversion, a separate scalar positive-transform defect using the ACTUAL
V_R again obeys all GW window bounds but misses every such selected scale
around R_n=exp(5T_n/2), with log(1/d(R_n))=3T_n/2+O(1).

The scope is still a nonimplication from an explicitly listed package of
necessary conditions. No claim is made that the example satisfies every
actual Ising two-point constraint. In particular no lattice Ising DLR law,
parameterized near-critical family, Ising four-tensor, or current law is
constructed, and the scalar defect is not the covariance field's cumulant.

## 2. Exact frozen base and the revised covariance

The base SF identity is 36,458 bytes / 888 LF, SHA256
`58f960f8dba80f64bf4cf314530e68abdc9cb0a1563b8f04fc8e4a3aa95a5ead`,
Git blob `232475dd23f00f5977aa6a846a1a43f6fd1c0749`. It is a dependency
for the elementary resolvent lemmas explicitly listed below, not a source
of the overly broad scope conclusion corrected above. An independent
review of this supplement must read these base proofs as well.

On Z^3, use

\[
 \omega(k)=2\sum_{j=1}^3(1-\cos k_j),\qquad
 Q_m(x)=\int_{[-\pi,\pi]^3}
          \frac{e^{ik\cdot x}}{m^2+\omega(k)}\frac{dk}{(2\pi)^3},
\]
\[
 T_n=3^n,\quad M_n=e^{2T_n},\quad m_n=M_n^{-1},
 \quad a_n=e^{-T_n/2},\quad m_*=e^{-6},
\]
\[
 G_{\rm bg}(x)=\int_0^{m_*}Q_m(x)\,dm,
 \quad Z=1+G_{\rm bg}(0)+\sum_{n\ge1}a_nQ_{m_n}(0),
\]
\[
 G(x)=Z^{-1}\left[\mathbf1_{\{x=0\}}+G_{\rm bg}(x)
                              +\sum_{n\ge1}a_nQ_{m_n}(x)\right].
 \tag{DC5}
\]

All masses, weights and the background are fixed before any source radius
or observation distance is chosen. Since sum a_n<infinity, every proof
in base SF Sections 2--4 preceding its special growth/plateau profile
applies to DC5. Precisely, the adopted lemmas and their proofs are:

* SF6--SF11: nonnegative resolvents; one positive Fourier density; the
  three spectral monotonicities; axial positive exponential mixture;
  coordinate site/bond reflection positivity, including a Gaussian field
  realization. Each proof uses only a fixed summable positive mass measure.
* SF12--SF13a: uniformly for m<=e^{-6} and integer k>=1,
  c k^{-1}exp(-Cmk)<=Q_m(ke_1)<=C k^{-1}exp(-cmk); both MMS directions;
  coordinate heat-kernel monotonicity; and the r^{-2} background envelope.
  These are lemmas about individual resolvents and the fixed background.
* SF14--SF18 and the following derivative paragraph: the exact full
  Gaussian Fourier representation; Q_m susceptibility comparable to
  R^2/(1+(mR)^2) and variance comparable to R^5/(1+(mR)^2); exact
  lambda_bR<=b^3 lambda_R and V_bR<=b^6 V_R; all fixed normalized
  logarithmic derivatives. Positive integration/summation is legitimate
  for the new a_n as well. No old special profile or old SQ conclusion is
  imported for the new weights.

These yield the actual source quantities, for every real R>=1,

\[
 \lambda_R=\sum_x w_R(x)G(x),\quad
 V_R=\sum_{x,y}w_R(x)w_R(y)G(x-y),\quad
 w_R(x)=e^{-|x|^2/(2R^2)},
\]
\[
 \Lambda(R)=1+R+\sum_{n\ge1}a_n\min\{R^2,M_n^2\},
 \quad \lambda_R\asymp\Lambda(R),\quad
 V_R\asymp R^3\Lambda(R).
 \tag{DC6}
\]

In particular, writing D(R)=V_R^2/R^3, there is C_D>=1 such that

\[
 C_D^{-1}b^3\le D(bR)/D(R)\le C_Db^7
 \quad(R\ge1,b\ge1).
 \tag{DC7}
\]

The proof is termwise 1<=Lambda(bR)/Lambda(R)<=b^2, followed by DC6.
G(0)=1, G>=0 and Poisson summation give
D(R)>=pi^3 R^3 on R>=1. The covariance still satisfies
c/(1+|x|)^2<=G(x)<=C/(1+|x|), G(x)->0, both MMS directions,
and all the source center/cosh comparisons. Constants may change from
the old example because Z changes, but remain finite and independent of
n,R. Every derivative and spectral comparison above retains the entire
real source mesh, not only the masses or record scales.

## 3. Why the old frozen amplitudes fail known necessary conditions

This section uses the OLD amplitudes b_n=exp(-T_n), with the old Z and
the same continuous background. Add a superscript old to its quantities.
The statements here are new corrections to the old scope, not changes to
the frozen file.

### 3.1 Its bubble grows only as log log R

Plancherel and omega(k)>=c|k|^2 imply for 0<m,l<=m_*,

\[
 \sum_x Q_m(x)Q_l(x)
 =\int\frac{dk/(2\pi)^3}{(m^2+\omega(k))(l^2+\omega(k))}
 \le\frac C{m+l}.
 \tag{DC8}
\]

The radial integral bound follows from
integral_0^infinity u^2/[(u^2+m^2)(u^2+l^2)]du=pi/[2(m+l)],
by partial fractions and continuity when m=l. Thus the background has
finite squared norm: integral_0^{m_*} integral_0^{m_*}(m+l)^{-1}dm dl
is finite. The white covariance also has finite squared norm.

For M_N<=R<M_(N+1), the squared norm of the sum of masses up to N is
at most C(N+1). Indeed each diagonal term b_j^2/m_j equals one, and
all off-diagonal terms are bounded by a constant times
sum_{j<k} b_j b_k/m_j=sum_{j<k}exp(T_j-T_k)<infinity.
For the last convergence, T_j<=T_k/3 for j<k and
sum_k k exp(-2T_k/3)<infinity.

By the base MMS/axial upper bound, the remaining tail is pointwise at
most C exp(-T_(N+1))/(1+|x|). Its squared sum inside the cube of radius
R, or with the Gaussian weight at R, is at most
C R exp(-2T_(N+1))<=C. The elementary shell estimate used here is
sum_{|x|_infinity<=R}(1+|x|)^{-2}<=CR; its Gaussian version follows
by summing the same shells with the Gaussian factor. Splitting into
past, tail and background, and using the squared triangle inequality,
therefore gives

\[
 \mathcal B_R^{\rm old},\ B_R^{{\rm G},{\rm old}}
 \le C[1+\log\log(e^e+R)].
 \tag{DC9}
\]

The finite initial range R<M_1 is absorbed in C. Hence the old example
violates not only B_R>=c log R, but also B_(16R)^2>=c log R.

### 3.2 Its DCP pointwise product tends to zero

Take integers r_n nearest exp(5T_n/2). At these radii the old background
contributes at most C/r_n^2. All old masses through n contribute at
most C r_n^{-1}exp[-c r_n/M_n], while the future mass sum contributes
at most C exp(-3T_n)/r_n. Therefore
g_old(r_n)<=C exp(-5T_n). The old source profile SF20, with only a
fixed change of radius, gives
chi_old(4r_n)<=C lambda_old(4r_n)<=C exp(3T_n).
The first comparison follows because the Gaussian at 4r_n is bounded
below by exp(-3/2) on the cube of radius 4r_n.

The axial bound and geometric series also give, for all r>=1,

\[
 J^{\rm old}_{4r}:=\sum_{k=0}^{4r}(k+2)g_{\rm old}(k)
 \le C\left[1+\log(2+r)+\sum_j b_j\min\{r,M_j\}\right].
 \tag{DC10}
\]

For r=r_n, the saturated past sum is at most C exp(T_n), and the
future sum is at most C r_n exp(-3T_n). Thus J_old(4r_n)<=C exp(T_n),
and

\[
 g_{\rm old}(r_n)
 [\chi_{4r_n}^{\rm old}+r_nJ_{4r_n}^{\rm old}]
 \le C e^{-3T_n/2}\longrightarrow0.
 \tag{DC11}
\]

This is an explicit incompatibility with DCP 1.3. The old scalar defect's
properties cannot repair a failed necessary inequality of its covariance.

## 4. The new amplitudes satisfy DCP 1.3 and quantitative bubble growth

Return to DC5. The decisive adjacent-mass identity is exact:

\[
 a_{n+1}a_nM_n
 =\exp[-T_{n+1}/2-T_n/2+2T_n]=1.
 \tag{DC12}
\]

For any integer r>=M_1 choose n so M_n<=r<M_(n+1). By the next mass
and m_(n+1)r<=1,
g(r)>=c a_(n+1)/r. In the axial history sum J_(4r), retain integers
k between M_n/2 and M_n; rounding changes constants only, since
M_n>=e^6. They lie below 4r. The nth mass gives
(k+2)g(k)>=c a_n throughout that interval. There are at least c M_n
such integers. Thus

\[
 r g(r)J_{4r}\ge c a_{n+1}a_nM_n=c.
 \tag{DC13}
\]

The nonnegative chi term is not needed. This proves DC1 for all sufficiently
large r. The finitely many smaller positive integer radii can be included
by decreasing c, because g(r)>0 and J_(4r)>=2g(0)=2.

For the bubbles choose n by M_n<=R<M_(n+1). On the cubic annulus
M_n/4<=|x|_infinity<=M_n/3, MMS and the nth axial bound give
G(x)>=c a_n/M_n. There are at least c M_n^3 sites. The annulus lies
in the cube of radius R and its Gaussian weight is at least exp(-1/6).
Consequently

\[
 \mathcal B_R,\ B_R^{\rm G}\ge c a_n^2M_n=c e^{T_n}.
 \tag{DC14}
\]

Since log R<log M_(n+1)=6T_n, division by log R proves DC3. All
finite initial radii are again absorbed to get the stated global
c log(2+R) lower bound. This proof is independent of invoking the
peer's Hardy theorem for a non-Ising field. Conversely, since both MMS
and DC1 hold, that theorem's deterministic Hardy proof has its stated
two-point premises available. No new actual-Ising Hardy result is claimed.

## 5. A direct lower bound for the reflected DCP sum

We now pay DC2 itself. This is additional to the parent's adjacent-mass
argument for DC1. All terms in the sum in DC2 are nonnegative: for
x_1 in [-r,r], |2r-x_1|>=|x_1|, and every product heat kernel used
to form Q_m is decreasing in the absolute value of each coordinate.
The background, the white term, and positive mass sums preserve this
coordinate monotonicity. The second factor is nonnegative as well.

### 5.1 An elementary one-dimensional heat-kernel estimate

Let P_t(k) be the law of the difference of two independent Poisson(t)
variables. There is a numerical c>0 such that

\[
 P_t(k)\ge c/\sqrt t
 \quad(t\ge16,\ k\in\mathbb Z,\ |k|\le2\sqrt t).
 \tag{DC15}
\]

Here is a direct verification. The elementary factorial bound
j!<=C sqrt(j)(j/e)^j, and Taylor's theorem for
-t+j+j log(t/j), imply that the Poisson(t) mass at j is at least
c/sqrt(t) whenever |j-t|<=2 sqrt(t), t>=16. More explicitly j/t lies
in [1/2,3/2]; the displayed exponent is bounded below by a fixed
negative constant because its first derivative vanishes at j=t and
its second derivative is -1/j on this interval. For k>=0 choose
j in [t-k/2-sqrt(t)/4,t-k/2+sqrt(t)/4]. Both j and j+k are nonnegative
and within 2 sqrt(t) of t, and this interval contains at least c sqrt(t)
integers. Summing the products of the two Poisson masses gives DC15.
Symmetry handles negative k.

Fourier integration by parts in
P_t(k)=(2pi)^{-1}integral exp[-2t(1-cos u)]exp(iku)du gives the exact
recurrence

\[
 P_t(k-1)-P_t(k+1)=(k/t)P_t(k).
 \tag{DC16}
\]

The periodic endpoint term vanishes. For integer r>=16,
1<=ell<=r/8, and t in [r^2,2r^2], telescoping DC16 at
k=r-ell+1,r-ell+3,...,r+ell-1 yields

\[
 P_t(r-\ell)-P_t(r+\ell)
 =\sum_{j=0}^{\ell-1}\frac{r-\ell+1+2j}{t}
                         P_t(r-\ell+1+2j)
 \ge c\ell/r^2.
 \tag{DC17}
\]

Every index is between 7r/8 and 9r/8, so DC15 applies and each
summand is at least c/r^2. The recurrence itself also makes the
nonnegativity of this particular difference transparent.

### 5.2 Massive lattice gradient and the reflected layer sum

For z in Z^2 with |z|_infinity<=r/4, DC15 gives
P_t(z_1)P_t(z_2)>=c/r^2 on that
same time interval. The resolvent heat-kernel representation and mr<=1
therefore imply

\[
 Q_m((r-\ell,z))-Q_m((r+\ell,z))
 =\int_0^\infty e^{-m^2t}
 [P_t(r-\ell)-P_t(r+\ell)]P_t(z_1)P_t(z_2)dt
 \ge c\ell/r^2.
 \tag{DC18}
\]

The integrand is nonnegative at all times by the coordinate monotonicity
proved in SF. On t in [r^2,2r^2], its first difference is at least
c ell/r^2, its transverse product is at least c/r^2, its mass factor
is at least exp(-2), and the interval has length r^2. This proves
the displayed lower bound with constants independent of m,r,ell,z.

Fix r>=M_1 and choose n by M_n<=r<M_(n+1). In DC2 retain only

\[
 1\le\ell\le\lfloor M_n/8\rfloor,\quad
 z\in[-\lfloor r/4\rfloor,\lfloor r/4\rfloor]^2\cap\mathbb Z^2,\quad
 x=(r-\ell,z),\quad y=x+e_2.
 \tag{DC19}
\]

These are distinct ordered nearest-neighbor pairs in the specified cube;
r>=e^6 ensures the transverse unit step remains in the cube. The chosen
ell is at most r/8. Reflection sends x to (r+ell,z), and
y-theta_r y=-2ell e_1. Applying DC18 to the next mass, for which
m_(n+1)r<=1, gives
G(x)-G(theta_r x)>=c a_(n+1) ell/r^2. For the second factor retain
the nth mass. Since 2ell m_n<=1/4, the axial lower bound gives
G(y-theta_r y)=g(2ell)>=c a_n/ell.
There are at least c r^2 transverse choices and at least c M_n layers.
Their contribution is therefore

\[
 \sum_{\text{pairs in DC19}}
 [G(x)-G(\theta_r x)]G(y-\theta_r y)
 \ge c a_{n+1}a_nM_n=c.
 \tag{DC20}
\]

All other summands are nonnegative, as checked before DC15, so this
proves DC2 for r>=M_1. It also extends to every integer r>=1 after
decreasing c over the finite initial range: take x=0,y=e_2. The white
term alone gives G(0)-G(2re_1)>=1/Z, because all other mass/background
differences are nonnegative, while g(2r)>0. Thus the finite initial
minimum is strictly positive. No reversed implication from DCP1.3,
off-axis positive-measure shorthand, or unproved continuum gradient
approximation enters this proof.

## 6. Genuine running maxima and quasirecord bands

For integer r>=1 set t=log r and H(r)=(r+1)^{3/2}g(r). Let
M_H(r)=max_{0<=k<=r}H(k), with H(0)=1. The axial bounds give upper
and lower envelopes, with fixed constants, of the form

\[
 H(r)\asymp_{c,C}
 e^{-t/2}+\sum_{n\ge1} A_n f_c(t-2T_n),
 \quad A_n=e^{T_n/2},\quad f_c(v)=e^{v/2-ce^v}.
 \tag{DC21}
\]

The notation means that c in the exponential may differ between the
upper and lower bounds; no equal asymptotic coefficient is asserted.
At r nearest M_n, the nth term gives H(r)>=c A_n->infinity.
Therefore there are infinitely many strict running records. At a strict
record r, H(r)=M_H(r); after removing finitely many small values these
give exactly the original unbounded-H SQ selection, with C_rec=1 and
any fixed positive threshold eta. A threshold-only set would not meet
this requirement and is not used.

Fix arbitrary finite C_rec>=1 and eta>0. Define the larger set
Q_C={r>=1: H(r)>=eta and M_H(r)<=C_rec H(r)}. It includes all
sufficiently large strict records. We prove its band containment.

For t in (2T_n+B,4T_n-B), choose B>=4 large. A nearest integer to
M_n lies below r once t>2T_n+B, so M_H(r)>=c A_n. For indices j<=n,
t-2T_j>=B. Taking B past the maximum of f_c makes f_c decreasing
there, and sum_{j<=n}A_j<=C A_n. Their total upper contribution to
H(r) is at most C A_n f_c(B). For j>=n+1, simply drop the exponential
cutoff in DC21. Since sum_{j>=n+1}a_j<=C a_(n+1), their contribution
is at most

\[
 C e^{t/2}a_{n+1}
 =C A_n e^{(t-4T_n)/2}\le C A_n e^{-B/2}.
\]

The background term is also at most C A_n exp(-B/2). Hence

\[
 H(r)/M_H(r)\le C[f_c(B)+e^{-B/2}].
 \tag{DC22}
\]

Choose one B=B(C_rec) so the right side is strictly smaller than
1/C_rec. Such a choice exists because both terms tend to zero. It is
independent of n. Thus Q_C avoids every interval
(2T_n+B,4T_n-B) in log coordinates. Taking B>=4 also covers the
entire finite initial region by the first band. Since T_(n+1)=3T_n,
the complement of these gaps is contained in

\[
 \{\log r:r\in Q_C\}
 \subseteq\bigcup_{n\ge1}[\tfrac43T_n-B,\ 2T_n+B].
 \tag{DC23}
\]

Empty initial gaps do not affect the statement; consecutive displayed
bands overlap exactly when the corresponding gap is empty.

The candidate bands are also populated for one fixed finite quasirecord
constant, not only an upper bound for a potentially empty set. For n>=2
and 2T_(n-1)<=t<=2T_n, the earlier masses have global maxima bounded
in total by C A_(n-1). The masses j>=n, at all earlier times u<=t,
contribute at most C exp((t-T_n)/2). The background and H(0) are
bounded constants. Consequently

\[
 M_H(r)\le C[A_{n-1}+e^{(t-T_n)/2}],\qquad
 H(r)\ge c e^{(t-T_n)/2}\quad(t\le2T_n).
 \tag{DC24}
\]

For 4T_n/3<=t<=2T_n the growing term is at least
exp(T_n/6)=A_(n-1). Thus every integer in this interval belongs to
Q_(C_0) for one fixed C_0 and all large n (also satisfying any fixed eta).
This claim concerns quasirecords. It does not assert that all of these
integers are strict running records; the latter's unboundedness was
proved separately from H being unbounded.

For any one fixed C_rec, set S_C={floor(r/16):r in Q_C} intersect [2,infinity).
The same original floor conversion, using r/32<=floor(r/16)<=r/16
for r>=32, gives

\[
 \{\log s:s\in S_C\}
 \subseteq\bigcup_{n\ge1}
 [\tfrac43T_n-\log16-B-\log2,\ 2T_n-\log16+B].
 \tag{DC25}
\]

In particular S_C is unbounded because it contains the converted strict
records. Any original running-record SQ list is a subset of S_1. The
larger fixed-C sets will all have the same gap obstruction, with constants
depending on C. There is no identification with the different peer-337
susceptibility-record set or its density law.

## 7. The actual normalizer at the bad radii and the scalar defect

For t between 2T_n+1 and 5T_n/2, the nth susceptibility term in DC6
is exp(7T_n/2). The earlier saturated sum is at most a constant times
exp(7T_n/6). The next and later unsaturated terms sum to at most
C exp(2t-3T_n/2)<=C exp(7T_n/2). The background exp(t) is smaller.
Therefore, uniformly throughout this interval,

\[
 \lambda_{e^t}\asymp e^{7T_n/2},\qquad
 D(e^t)\asymp e^{3t+7T_n}.
 \tag{DC26}
\]

At its right endpoint the next mass has caught up to the old plateau;
we do not extend the plateau to 3T_n. Put R_n=exp(5T_n/2). Then
D(R_n) asymptotic-comparable to exp(29T_n/2). The unit source interval
t in [2T_n+1,2T_n+2] has D comparable to exp(13T_n+3(t-2T_n)).
These are the only special profile estimates needed below.

Fix C_rec and its B in DC25; choose P>B+log16+log2+4. Put p(t)=0
on the open intervals (2T_n+P,4T_n-P) and p(t)=1 elsewhere, omitting
empty intervals. By DC25, p=1 on [log s-1,log s+1] for all s in S_C.
Using the ACTUAL D from DC6, define the single fixed positive measure

\[
 d\mu(v)=c_*D(\sqrt v)p(\tfrac12\log v)\mathbf1_{v\ge1}\frac{dv}{v},
 \quad c_*=[2C_D(\Gamma(3/2)+\Gamma(7/2))]^{-1},
\]
\[
 F(R)=2+\int_1^\infty e^{-v/R^2}d\mu(v),\quad
 K(R)=R^3F(R),\quad d(R)=F(R)/(2D(R)).
 \tag{DC27}
\]

As in the base proof, the cutoff at one avoids the small-R lattice
behavior D(R)~R^{-3}. DC7 implies polynomial mass at infinity. Both
F and K are positive Laplace transforms in R^{-2}; the latter follows
by convolution with the transform R^3=a^{-3/2}. On R>=1,

\[
 0<d(R)\le\pi^{-3}+1/4<1/2,
 \quad K(R)\ge2R^3,
\]
\[
 d(r)\le C_D(R/r)^7d(R)\quad(1\le r\le R),\qquad
 d(bR)\le64d(R)^{1/(2b^2-1)}\quad(b\ge1).
 \tag{DC28}
\]

For clarity these proofs use no old special profile. Substitution v=R^2z
in DC27, and DC7 below and above z=1, bound F/D by 2/D+1/2; use
D>=pi^3R^3. The backward bound uses increasing F and DC7. For the
forward bound positive Laplace Hölder with theta=1/(2b^2-1) gives
K(bR)<=K(R)^theta K(sqrt(2)bR)^{1-theta}. Normalize both endpoints
by the target V(bR), using its monotonicity, d<=1, and the exact
V(sqrt(2)bR)<= (sqrt(2))^6 V(bR). This gives the constant 64.
The source normalization jets and the positive-transform moment estimate
F(sqrt(2)R)/F(R)<=C/d(R) likewise prove every fixed derivative bound
|partial_(log R)^j d|<=C_j d[1+log(C/d)]^j. The proof is Markov's
bound min{1,(C/d)exp(-u/2)} for the transformed energy tail, followed
by moment integration and the reciprocal jets of D. No derivative of p
or actual four-spin interpretation is used.

On every sufficiently large s in S_C, restricting DC27 to
v/s^2 in [exp(-2),exp(2)], where p=1, and using DC7 gives
d(s)>=c_0>0. At the bad radius R_n, however, p vanishes whenever

\[
 -T_n/2+P<h<3T_n/2-P,\qquad h=\log(\sqrt v/R_n).
\]

The exact substitution dv/v=2dh gives

\[
 d(R_n)=D(R_n)^{-1}
 +c_*\int_{h\ge-\log R_n}e^{-e^{2h}}
       \frac{D(R_ne^h)}{D(R_n)}p(\log R_n+h)dh.
 \tag{DC29}
\]

For h below the gap DC7 bounds the ratio by C_D exp(3h), and above
the gap by C_D exp(7h). DC26 and the Gaussian tail integral imply

\[
 d(R_n)\le C e^{-29T_n/2}+C e^{-3(T_n/2-P)}
                 +C\exp[-\tfrac12 e^{3T_n-2P}].
 \tag{DC30}
\]

For the last term set z=exp(2h) and bound the remaining integral of
exp(-z)z^{5/2} above z=exp(3T_n-2P) by C exp(-z/2) at its lower
endpoint. For the matching lower bound restrict log sqrt(v) to
[2T_n+1,2T_n+2]. It has p=1, and DC26 gives a D-ratio bounded below
by c exp[3(log sqrt(v)-5T_n/2)]. The other exponential is bounded
below on this unit interval for large n. Thus

\[
 d(R_n)\asymp e^{-3T_n/2},\qquad
 L_n=\log(1/d(R_n))=\tfrac32T_n+O(1).
 \tag{DC31}
\]

Every preceding member s of S_C has log(R_n/s)>=T_n/2-O(1), by
DC25. Every succeeding member has log(s/R_n)>=3T_n/2-O(1), because
the next possible band begins at (4/3)T_(n+1)=4T_n, with a fixed
floor/constant loss. Therefore

\[
 \sup_{s\in S_C,\,s\le R_n}[L_n-7\log(R_n/s)]
 \le-2T_n+O(1)\longrightarrow-\infty,
\]
\[
 \sup_{s\in S_C,\,s\ge R_n} L_n(R_n/s)^2
 \le C T_n e^{-3T_n}\longrightarrow0.
 \tag{DC32}
\]

Both sufficient GW window conditions fail even on the larger fixed-C
quasirecord set, hence on any original strict-running-record SQ list.
The two-point covariance satisfying DC1--DC3 and the source normalizer
are fixed throughout; only the separate scalar defect uses the chosen
fixed quasirecord constant to set the guard width P.

## 8. Established scope, remaining obligations, and provenance

The supplement establishes compatibility with the stated conclusions of
DCP 1.2 and 1.3, with the stronger Hardy bubble bound, and with the
explicit SF two-point/source package. It repairs the old example's
bounded-threshold selection by using genuine running maxima. These
claims have complete proofs above and in the precisely identified base
lemmas. They are awaiting independent mathematical review.

It remains false that the only possible unpaid information is a fourth
cumulant identity. Further necessary pure two-point conditions could still
exclude this example. We have not proved that the entire catalogue of
actual Ising conditions, including finite-domain/parameter-dependent
relations, is exhausted by the tested package. Nor does inequality
compatibility with DC2 supply a reflected-current law. K remains a
continuous positive scalar transform, without the lattice four-tensor
support, repeated-index identities, joint two-/four-point compatibility,
or a DLR realization. The Gaussian field realizing G has zero fourth
cumulant, so it cannot supply this K. Nothing here is a counterexample
to the original critical Ising problem or its proposed non-Gaussian limit.

No original Ising bounded-H branch theorem is developed here; root's
dcp_scale23 investigator handles that separate route. The existing
peer-332 Gaussian-radius-memory theorem already converts DCP input to
a history inequality and positive logarithmic density. No such conversion
or recurrence result is claimed new. The new work here is the explicit
stronger spectral construction, verification of the additional inequalities
(especially the reflected lower bound), actual running-record bands,
and exact-normalizer scalar nonintersection.

Direct sources and actual reading scope:

| Source | Immutable identity / locator | Actual reading scope for this continuation |
| --- | --- | --- |
| Frozen SF base | 36,458 B / 888 LF; SHA256 `58f960f8dba80f64bf4cf314530e68abdc9cb0a1563b8f04fc8e4a3aa95a5ead`; blob `232475dd23f00f5977aa6a846a1a43f6fd1c0749` | Authored and completely read in the previous stage; exact bytes reverified at this continuation's start. Adopt only the proofs itemized in Section 2 and the old profile explicitly used for the failure calculation. Not independently reviewed. |
| Duminil-Copin--Panis, arXiv:2404.05700v2 | [fixed PDF](https://arxiv.org/pdf/2404.05700v2), web extraction `turn46view0`, `turn48view1` | Direct extraction read LF0--425 (printed pp.1--6, including Theorems 1.2/1.3 and the complete displayed 1.3 derivation) and LF541--647 (printed p.8, bubble proof and Remark 1.9). The extraction labels the remark's bound (1.41), while a separate intake used (1.42); the theorem/remark and mathematical expression are the binding identifiers. No full-PDF byte hash or complete primary-paper read is claimed. |
| `batch23-dcp-peer333-critical-bubble-hardy-growth.md` | 10,546 B / 264 LF; SHA256 `3ee408346c6e3a7f8882b1a16e6b8a5f4cb12cc6a6f82d516772c6e71fc33669`; blob `fc7b6a9e885b49b49d32bb7dbfece789aa22b1da` | LF1--250 and LF251--264, complete. Its actual-Ising priority and stronger bubble statement are retained; our constructed covariance's quantitative bubble bound is proved directly in DC14. Its linked review was not freshly read. |
| `batch23-dcp-peer333-square-root-plane-contacts.md` | 12,087 B / 245 LF; SHA256 `9f6670858ea3e5181897a00895592d17d6bf17068bdbf47c244c61ecf7d1dcc5`; blob `77a199ed444beac95363118679e9e1748b455c94` | LF1--140, including SQ5--SQ11, the actual Hardy premise and the distinct bounded/unbounded H selection rules. No complete-body read is claimed in this continuation. |
| `batch23-dcp-peer332-gaussian-radius-memory.md` | 22,726 B / 471 LF; SHA256 `7a8f4501ce388170d3d6ccc8c21b43463e2ceac11dbba473b594151e4e8d88fd`; blob `b034e6e2ba12e38c51fe0d0c667c3969223c1f80` | LF1--155, result/source interface and beginning of the DCP conversion; context/overlap only, not a premise of the construction. Its full proof and review were read by the separate dcp_scale23 investigator, not claimed read by this author here. |

The parent/root identified the missing DCP/Hardy constraints, proposed
a_n=exp(-T_n/2) and the adjacent-mass product, and suggested the expected
quasirecord intervals and retained bad radius. Those are substantive
development contributions. This author supplied the complete old-example
failure proof, all-scale compatibility proofs, running-maximum bounds,
heat-kernel reflected-gradient argument, and scalar normalization/gap
verification. No participant in that development is counted as an
independent mathematical reviewer. No enumeration or numerical experiment
was executed. Only this new scratch supplement was written; frozen SF,
all repository units, and all remote objects remain unchanged.
