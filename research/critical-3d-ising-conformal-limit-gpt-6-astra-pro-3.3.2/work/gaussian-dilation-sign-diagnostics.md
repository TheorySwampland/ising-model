# Actual positive-probe tails and Gaussian-dilation sign diagnostics

Author: `full_sequence`. Date: 2026-10-06.
Continuation from the `3.3.2` published head `902ef0a` and the frozen
`signed-cumulant-current-response.md` proof.

All native statements concern the prescribed critical free
nearest-neighbor Ising state on \(\mathbb Z^3\). This note first
proves new large-scale estimates: every fixed nonzero nonnegative
Schwartz probe has standardized fourth deficit uniformly below the
binary endpoint two, and all its scalar tangent laws have two-sided
tails bounded below by \(\exp[-C_f(1+x^6)]\). The tail theorem
comes from packing positive blocks, a suggestion of `source_audit`;
its proof and all scale quantifiers are retained below. The note then checks what exact Gaussian-source
calculations say about a possible spatial sign argument. The Gaussian
deficit decreases at sufficiently small positive width. Several
stronger endpoint-order intermediates fail in the actual model, but the
Gaussian-averaged large-scale sign remains undecided.

## 1. A positive quadratic covariance lemma

Let \(A,B,C\) be spin sums with finite nonnegative coefficients,
and put \(S=A+B+C\). GKS2 implies nonnegative covariance between
any two polynomials that have nonnegative coefficients in spin
monomials. Coincident spin indices are reduced by \(\sigma_x^2=1\);
that reduction preserves coefficient nonnegativity.

The polynomial

\[
S^2-2AB=A^2+B^2+C^2+2AC+2BC
\]

has nonnegative coefficients, as does \(AB\). Hence

\[
\operatorname{Cov}(S^2,AB)
\ge2\operatorname{Var}(AB).
\tag{1.1}
\]

Cauchy--Schwarz gives
\(\operatorname{Var}(S^2)\ge4\operatorname{Var}(AB)\) if
\(\operatorname{Var}(AB)>0\); the conclusion is trivial otherwise.
GKS2 applied to \(A^2,B^2\) also gives

\[
\mathbb E A^2B^2\ge \mathbb E A^2\mathbb E B^2.
\]

At zero field all the spin sums are centered. Therefore

\[
\boxed{
\operatorname{Var}(S^2)
\ge4\left(\operatorname{Var}A\operatorname{Var}B
                -\operatorname{Cov}(A,B)^2\right).
}
\tag{1.2}
\]

This is a lower bound; it does not replace the ordinary four-point
upper pairing inequality. Absolutely summable nonnegative coefficients
are allowed by truncation, since every spin is bounded.

## 2. Every fixed positive probe stays away from the binary endpoint

For a fixed real nonzero \(f\in\mathcal S(\mathbb R^3)\) with
\(f\ge0\), let

\[
S_{f,N}=\sum_x f(x/N)\sigma_x,\qquad
V_{f,N}=\mathbb E S_{f,N}^2,
\qquad Y_{f,N}=S_{f,N}/\sqrt{V_{f,N}},
\]
\[
\mathcal B_{f,N}=3-\mathbb E Y_{f,N}^4.
\tag{2.1}
\]

Choose the tail of scales on which \(V_{f,N}>0\). The construction
below provides such a tail directly.

**Theorem.** There are \(\delta_f>0\) and \(N_f<\infty\)
such that for every real \(N\ge N_f\),

\[
\boxed{
\mathbb E[(Y_{f,N}^2-1)^2]
=2-\mathcal B_{f,N}\ge\delta_f.
}
\tag{2.2}
\]

Consequently no own-variance-normalized scalar subsequence for this
probe can have the symmetric two-point law on \(\{-1,1\}\) as
its limit. The theorem does not bound \(\mathcal B_{f,N}\) away
from zero and hence does not establish non-Gaussianity.

### Native covariance comparisons used in the proof

Fix once and for all a smooth bump \(0\le\eta\le1\), supported
in the Euclidean unit ball and positive on a smaller ball, and write
\(V_\eta(M)=\operatorname{Var}\sum_x\eta(x/M)\sigma_x\).
The positive plateau gives, for some fixed \(c,C>0\),

\[
V_\eta(M)\ge cM^3\chi_{\lfloor cM\rfloor}
\tag{2.3}
\]

at all sufficiently large real \(M\). To see this, restrict both
sites to a cube inside the positive plateau and sum displacements in
a smaller cube; each displacement has at least \(cM^3\) admissible
starting sites.

MMS and the audited sliding infrared comparison give

\[
G(z)\le\frac{C\chi_{|z|_\infty}}{|z|_\infty^3},\qquad
\chi_L\le C(L/K)^2\chi_K\quad(L\ge K\ge1).
\tag{2.4}
\]

The fixed-radius adjustments and integer parts are absorbed in the
constants. These are correlations of the critical infinite state. The
primary sliding statement is Aizenman--Duminil-Copin,
[arXiv:1912.07973v4, Theorem 5.6](https://arxiv.org/html/1912.07973v4#S5.Thmtheorem6);
its hypotheses and the MMS passage were audited in the unit's
`source-audit.md` and `fourth-moment-variance-reconstruction.md`.

If \(k\in\mathbb Z^3\) obeys \(|k|/M\asymp R\), with
\(R\) larger than a fixed constant, the two bump supports are
separated by distance comparable to \(RM\). Applying (2.4) to
every cross displacement and using their \(O(M^3)\) lattice
\(\ell^1\) sums gives

\[
0\le\operatorname{Cov}\left(
\sum_x\eta(x/M)\sigma_x,
\sum_x\eta((x-k)/M)\sigma_x\right)
\le\frac{C}{R}V_\eta(M).
\tag{2.5}
\]

For detail, the cross sum is at most
\(CM^6\chi_M/(RM^3)=CM^3\chi_M/R\); (2.3) and a fixed-ratio
instance of (2.4) compare the last expression to \(V_\eta(M)/R\).
The constant is independent of \(R\), \(M\), and a rounding
error of bounded lattice size.

For any fixed Schwartz \(f\), the convolution estimate

\[
\sum_x|f(x/N)f((x+z)/N)|
\le C_{f,s}N^3(1+|z|/N)^{-s}
\]

and (2.4), summed in dyadic shells with \(s>2\), imply

\[
V_{f,N}\le C_fN^3\chi_{\lfloor N\rfloor}.
\tag{2.6}
\]

The convolution estimate follows by assigning at least half of the
displacement to one of the two rapidly decaying factors. On the
\(j\)-th shell the susceptibility grows by at most \(C2^{2j}\),
whereas the envelope decays by \(2^{-sj}\). No asymptotic power
law of \(G\) is used.

### Two positive subprobes with exact lattice translations

Choose a Euclidean ball \(B(u_0,r)\) on which \(f\ge m>0\).
Fix \(R\) large enough that the right side of (2.5), divided by
\(V_\eta\), is at most \(1/2\); increase \(R\) if necessary
to ensure disjoint bump supports. Choose a fixed
\(0<\rho<\min\{1,r/[4(R+2)]\}\). The points

\[
a=u_0-(R\rho/2)e_1,\qquad b=u_0+(R\rho/2)e_1
\]

and their radius-\(\rho\) balls lie strictly inside \(B(u_0,r)\).
For each real \(N\), put \(M=\rho N\), choose
\(a_N\in\mathbb Z^3\) within bounded distance of \(Na\), and
set

\[
k_N=\lfloor RM\rceil e_1,\qquad b_N^{\rm site}=a_N+k_N.
\]

The notation \(b_N^{\rm site}\) is a lattice site, unrelated to
the spin normalizer. For sufficiently large real \(N\), the two
sampled bump supports remain inside the positive ball, are disjoint,
and have separation \(R+O(M^{-1})\) in units of \(M\). Define

\[
A_N=m\sum_x\eta((x-a_N)/M)\sigma_x,\qquad
B_N=m\sum_x\eta((x-b_N^{\rm site})/M)\sigma_x.
\tag{2.7}
\]

At every sampled site, their summed coefficient is at most \(f(x/N)\).
Indeed each coefficient is at most \(m\), its support lies where
\(f\ge m\), and the two supports are disjoint. Thus
\(S_{f,N}=A_N+B_N+C_N\) with a remainder having nonnegative
coefficients **exactly**, not up to a rounding error.

Translation invariance gives

\[
\operatorname{Var}A_N=\operatorname{Var}B_N=m^2V_\eta(M),
\qquad
0\le\operatorname{Cov}(A_N,B_N)
\le\tfrac12m^2V_\eta(M).
\tag{2.8}
\]

For the fixed ratio \(M/N=\rho\), (2.3)--(2.6) supply a finite
constant \(K_{f,\eta,\rho}\) such that

\[
V_{f,N}\le K_{f,\eta,\rho}V_\eta(M)
\tag{2.9}
\]

for every sufficiently large real \(N\). For example the native
bounds give a constant of order at most a fixed multiple of
\(\rho^{-5}\); no optimal dependence is needed.

Apply (1.2), (2.8), and (2.9). Since
\(\operatorname{Var}(S_{f,N}^2)/V_{f,N}^2
=\mathbb E[(Y_{f,N}^2-1)^2]\),

\[
\mathbb E[(Y_{f,N}^2-1)^2]
\ge\frac{3m^4V_\eta(M)^2}{V_{f,N}^2}
\ge\frac{3m^4}{K_{f,\eta,\rho}^2}>0.
\tag{2.10}
\]

Taking the minimum of this last constant with one gives a convenient
choice of \(\delta_f\). This proves (2.2). The ordinary Ising
moment envelope makes fourth powers uniformly integrable under the
own variance normalization, so the bound passes to any scalar-law
limit. A symmetric variance-one two-point law has fourth moment one
and would contradict (2.2). \(\square\)

## 3. Packing gives two-sided tails for every scalar tangent

The constants in this section depend on the fixed nonzero nonnegative
Schwartz function \(f\), the chosen fixed bump \(\eta\), and
the prescribed state. They are independent of the block count and the
lattice scale.

**Packing theorem.** There are constants \(c_f,C_f>0\) such that,
for every integer \(m\ge1\) and every real
\(N\ge C_fm^{1/3}\),

\[
\boxed{
\mathbb P\left(Y_{f,N}\ge c_fm^{1/6}\right)
\ge\frac12\,24^{-m},
\qquad
\mathbb P\left(Y_{f,N}\le-c_fm^{1/6}\right)
\ge\frac12\,24^{-m}.
}
\tag{3.1}
\]

If \(Y_{f,N_j}\Rightarrow Y_f\) along any real sequence
\(N_j\to\infty\), there is a constant \(C'_f<\infty\),
independent of the subsequence and its limit, such that

\[
\boxed{
\mathbb P(Y_f\ge x)\ge e^{-C'_f(1+x^6)},\qquad
\mathbb P(Y_f\le-x)\ge e^{-C'_f(1+x^6)}
\quad(x\ge0).
}
\tag{3.2}
\]

In particular every such scalar tangent has unbounded support in both
directions. Its moment generating function satisfies

\[
\boxed{
c'_f|t|^{6/5}-C''_f
\le\log\mathbb E e^{tY_f}\le t^2/2
\qquad(t\in\mathbb R)
}
\tag{3.3}
\]

for suitable positive constants. These bounds are compatible with a
Gaussian law and do not provide the non-Gaussian anchor required by the
full-sequence reconstruction theorem.

### 3.1 Packing with constants uniform in the number of blocks

Choose a closed physical cube
\(Q=u_0+[-\ell,\ell]^3\), with \(0<\ell\le1\), on which
\(f\ge a_f>0\). Let \(k=\lceil m^{1/3}\rceil\), and
partition \(Q\) into \(k^3\) equal cubes. Select any \(m\)
of their centers \(u_1,\ldots,u_m\), and put

\[
\rho_m=\frac{\ell}{4k},\qquad M=\rho_mN.
\tag{3.4}
\]

Distinct centers are at distance at least \(8\rho_m\), and each
is at distance at least \(4\rho_m\) from the boundary of \(Q\).
Choose integer sites \(u_{i,N}\) by rounding \(Nu_i\) in each
coordinate. If \(M\) is larger than a fixed constant, the physical
rounding error is at most \(\rho_m/4\). Hence all supports of

\[
A_{i,N}=a_f\sum_x\eta((x-u_{i,N})/M)\sigma_x
\tag{3.5}
\]

are disjoint and lie inside \(Q\). The same bump \(\eta\)
and the same real lattice scale \(M\) are used for all blocks.
Translation invariance gives identical variances
\(V_{i,N}=a_f^2V_\eta(M)\).

There is an exact decomposition

\[
S_{f,N}=\sum_{i=1}^m A_{i,N}+C_N,
\tag{3.6}
\]

where \(C_N\) is a spin sum with nonnegative coefficients. This is
a statement about coefficients, not a pointwise inequality between
random spin sums. It follows because at most one block is active at a
site, its coefficient is at most \(a_f\), and \(f\ge a_f\)
on that support.

Combining the plateau lower bound (2.3), the Schwartz upper bound
(2.6), and the sliding infrared comparison (2.4) gives

\[
\frac{V_{i,N}}{V_{f,N}}
\ge c\frac{M^3\chi_{\lfloor cM\rfloor}}
             {N^3\chi_{\lfloor N\rfloor}}
\ge c_f\left(\frac MN\right)^5
=c_f\rho_m^5
\ge c_f^{\rm var}m^{-5/3}.
\tag{3.7}
\]

All constants here are uniform in \(m\): the ratio comparison in
the second step is the all-scale bound
\(\chi_N\le C(N/(cM))^2\chi_{cM}\). Integer parts have
bounded relative error once \(M\) is larger than a fixed constant.
Also \(k\le2m^{1/3}\), so \(\rho_m\ge\ell/(8m^{1/3})\).
It follows that one condition \(N\ge C_fm^{1/3}\) ensures all
the support, rounding, plateau, and variance bounds simultaneously.
No limiting current theorem for growing windows is used.

### 3.2 Positive events, including the remainder

The ordinary Ising four-point pairing inequality implies
\(\mathbb E A_{i,N}^4\le3V_{i,N}^2\). Paley--Zygmund applied
to \(A_{i,N}^2\) gives

\[
\mathbb P\left(A_{i,N}^2\ge V_{i,N}/2\right)\ge\frac1{12}.
\]

Since \(A_{i,N}\) is symmetric under global spin flip and the
threshold is positive,

\[
\mathbb P\left(A_{i,N}\ge\sqrt{V_{i,N}/2}\right)
\ge\frac1{24}.
\tag{3.8}
\]

The remainder \(C_N\) is also symmetric, so
\(\mathbb P(C_N\ge0)\ge1/2\). All \(m+1\) events

\[
\{A_{i,N}\ge\sqrt{V_{i,N}/2}\},\qquad\{C_N\ge0\}
\]

are increasing functions of the spin configuration, because all their
linear coefficients are nonnegative. FKG, iterated over this fixed
finite collection, gives the joint probability lower bound
\((1/2)24^{-m}\). The blocks are not assumed independent.

For a Schwartz source the remainder can have infinite support. Its
coefficients are absolutely summable at each fixed \(N\), so finite
truncations converge uniformly as random variables. Apply FKG first
to bounded increasing continuous approximations of the threshold
indicators and to the finite truncations. Pass the truncation limit,
then use decreasing continuous approximations of the closed threshold
events. This proves exactly the same inequality, including possible
atoms at the thresholds.

On that joint event, (3.6)--(3.7) give

\[
Y_{f,N}
\ge\sum_{i=1}^m\sqrt{\frac{V_{i,N}}{2V_{f,N}}}
\ge\sqrt{c_f^{\rm var}/2}\,m^{1/6}.
\]

This proves the positive tail in (3.1); the negative tail follows by
global spin flip. The argument uses only native covariance comparison,
the ordinary fourth-moment bound, and FKG.

### 3.3 Passage to every scalar tangent

Fix an integer \(m\) before taking a subsequence
\(Y_{f,N_j}\Rightarrow Y_f\). Its scale threshold is eventually
satisfied. The set \([c_fm^{1/6},\infty)\) is closed.
Portmanteau therefore has the useful direction

\[
\mathbb P(Y_f\ge c_fm^{1/6})
\ge\limsup_j\mathbb P(Y_{f,N_j}\ge c_fm^{1/6})
\ge\frac12\,24^{-m}.
\tag{3.9}
\]

No continuity assumption on the limiting distribution function is
needed. For a prescribed \(x\ge0\), choose
\(m=\max\{1,\lceil(x/c_f)^6\rceil\}\). The threshold in
(3.9) is at least \(x\), proving the positive half of (3.2),
with a constant uniform over tangent laws. Spin-flip symmetry passes
under weak convergence and proves the other half.

The positive-source Ising moment envelope gives
\(\mathbb E e^{tY_{f,N}}\le e^{t^2/2}\) and passes to the
limit. For the lower bound, (3.2) gives for every \(x\ge0\)

\[
\mathbb E e^{tY_f}\ge
\exp\bigl(|t|x-C'_f(1+x^6)\bigr),
\]

using the appropriate tail according to the sign of \(t\).
Taking \(x=(|t|/(6C'_f))^{1/5}\) proves (3.3). This also
shows directly why the tangent cannot have bounded support.

### 3.4 Independent moment check

There is a separate exact check of the growth exponent. Expand
\(S_{f,N}^{2m}\) using (3.6). Every multinomial term has a
nonnegative expectation by GKS1, since it is a polynomial with
nonnegative coefficients in even spin monomials. Selecting the term
\(\prod_iA_{i,N}^2\), whose coefficient is \((2m)!/2^m\),
and then applying GKS2 repeatedly gives

\[
\mathbb E Y_{f,N}^{2m}
\ge\frac{(2m)!}{2^m}
\prod_{i=1}^m\frac{V_{i,N}}{V_{f,N}}
\ge\frac{(2m)!}{2^m}
       (c_f^{\rm var}m^{-5/3})^m.
\tag{3.10}
\]

Consequently \(\|Y_{f,N}\|_{2m}\ge c_f^{\rm mom}m^{1/6}\)
on the same range of \(m,N\). Fixed moments pass to every scalar
tangent by the uniform Ising higher-moment envelope. This reproduces
unbounded support and the moment-generating growth exponent, while
the FKG event proof gives the sharper explicit tail statement (3.2).

## 4. The exact Gaussian starts by decreasing at small width

Take the fixed profile \(f(u)=e^{-|u|^2/2}\), allowing every real
width \(N>0\) for this local diagnostic. Set

\[
q=e^{-1/(2N^2)},\qquad
S(q)=\sum_{x\in\mathbb Z^3}q^{|x|^2}\sigma_x,
\qquad A=\sum_{|e|=1}\sigma_e.
\]

For \(|q|<1\), the sum converges in bounded random variables,
locally uniformly on the complex disk. Thus its second and fourth
moments are analytic there. Near zero its variance has value one and
has no zeros in a sufficiently small disk, so the standardized fourth
deficit is analytic as well.

Write

\[
a=\mathbb E[\sigma_0A]=6G(e_1),\qquad
v=\mathbb E A^2,\qquad D=v-a^2.
\tag{4.1}
\]

The source has expansion
\(S(q)=\sigma_0+qA+q^2A_2+O(q^3)\), where \(A_2\) sums
the twelve sites of squared Euclidean distance two. If
\(a_2=\mathbb E[\sigma_0A_2]\), then

\[
\mathbb E S(q)^2
=1+2a q+(v+2a_2)q^2+O(q^3),
\]
\[
\mathbb E S(q)^4
=1+4a q+(6v+4a_2)q^2+O(q^3).
\]

Subtracting the square of the first expression cancels the second-shell
term and gives

\[
\boxed{
\mathcal B(q)=2-4Dq^2+O(q^3).
}
\tag{4.2}
\]

The coefficient is strictly positive. In fact
\(D=\mathbb E(A-a\sigma_0)^2\). Condition on the even
sublattice, which contains \(\sigma_0\). The six spins in
\(A\) are conditionally independent and each conditional variance
is at least \(\operatorname{sech}^2(6\beta_c)\). Therefore

\[
\boxed{D\ge6\operatorname{sech}^2(6\beta_c)>0.}
\tag{4.3}
\]

Analyticity justifies differentiating (4.2), and
\(\partial_{\log N}q=q/N^2\). Consequently

\[
\boxed{
\partial_{\log N}\mathcal B_N
=-\frac{8Dq^2}{N^2}+O(q^3/N^2)<0
}
\tag{4.4}
\]

for every sufficiently small positive \(N\). The remainder is
controlled, not a formal truncation: bounded absolute source sums on
a fixed small complex circle and a positive lower bound on the modulus
of the complex variance there give uniform coefficient estimates by Cauchy's formula.

Thus a low-width expansion of the actual Gaussian source provides no
increase. It rigorously gives an initial interval of decrease. It does
not cover the asymptotic regime \(N\to\infty\), and no numerical
value of \(G(e_1)\) or unproved correlation asymptotic has entered.

## 5. Native failures of stronger endpoint-order intermediates

Let \(I\) and \(\mathsf Q_w\) be the endpoint/current
construction in `signed-cumulant-current-response.md`, and
\(K_4=-U_4\). Three different order proposals must be separated:
monotonicity of the current meeting likelihood at fixed endpoints,
stochastic ordering of an endpoint statistic after conditioning on a
meeting, and the one averaged mean comparison required by Gaussian
dilation.

### 5.1 The meeting likelihood can increase with relative spread

Fix nonzero \(x\). For the endpoint pairs \((0,0;x,x)\), the
meeting probability is \(G(x)^2\). For \((0,2x;x,x)\), the
repeated-label four-point identity gives

\[
\mathbb P^{0,2x;\varnothing}(0\leftrightarrow x)
=\frac{G(x)^2}{G(2x)}.
\tag{5.1}
\]

Both formulas may be read as limits of finite-box probabilities, using
the retained endpoint kernel. Since \(0<G(2x)<1\), the second
probability is strictly larger. Yet the relative spread
\(R_4=\sum_i|x_i-\bar x|^2\) is \(|x|^2\) in the first
configuration and \(2|x|^2\) in the second. Hence the meeting
likelihood is not a decreasing function of total relative spread.
At four identical endpoints the meeting probability is one, so an
increase from spread zero to \((0,0;x,x)\) instead decreases the
probability. There is no universal pointwise sign in either direction.

These configurations all have positive endpoint weight under every
full Gaussian source. Nevertheless a pointwise failure does not decide
the sign after summing those configurations together with all others.

### 5.2 Even the raw connected kernel is not ordered by total spread

The repeated-label identities give

\[
K_4(0,0,x,x)=2G(x)^2,\quad R_4=|x|^2,
\]
\[
K_4(0,0,0,2x)=2G(2x),\quad R_4=3|x|^2.
\tag{5.2}
\]

For \(x=Le_1\), the native infrared bound and the independently
audited strict axial logarithmic lower growth imply

\[
G(Le_1)^2\le C^2L^{-2},\qquad
\frac{L^2G(2Le_1)}{\log L}\longrightarrow\infty.
\]

Thus

\[
\boxed{
\frac{K_4(0,0,0,2Le_1)}{K_4(0,0,Le_1,Le_1)}
=\frac{G(2Le_1)}{G(Le_1)^2}\longrightarrow\infty.
}
\tag{5.3}
\]

The violation of a pointwise decreasing-spread rule is unbounded.
The source of the strict lower input, including its proof and
all-scale hypotheses, is the equal-standing unit's
[axial logarithmic growth note](https://github.com/TheorySwampland/ising-model/blob/f0b3f4bdf6165b10c6b543626709258e0f2dc13d/research/critical-3d-ising-conformal-limit-2/msg/axial-logarithmic-growth.md),
also independently rechecked in this unit's
`review-even-local-fields-source-audit.md`. Its stated conclusion is
\(L^2G(Le_1)/\log L\to\infty\); replacing \(L\) by \(2L\)
gives the input above. No exponent existence is being imported.

The two configurations have different coincidence patterns, two plus
two versus three plus one. This diagnostic therefore does not settle
estimates restricted to separated macroscopic endpoints or the total
Gaussian-weighted contribution of near-diagonal configurations.

### 5.3 Conditioning on meeting can enlarge both extreme radius tails

Consider a source supported on \(\{0,x\}\), with weights
\((1,q)\), \(q>0\), and set \(g=G(x)\in(0,1)\). Let
\(M\) be the number of the four endpoint labels that equal \(x\).
The total squared absolute endpoint radius is \(M|x|^2\).
Before normalization, its weights under the independent-pair law and
its weights with the meeting event inserted are:

| \(M\) | Endpoint weight | Endpoint weight with \(I\) |
| --- | --- | --- |
| 0 | \(1\) | \(1\) |
| 1 | \(4gq\) | \(4gq\) |
| 2 | \((2+4g^2)q^2\) | \(6g^2q^2\) |
| 3 | \(4gq^3\) | \(4gq^3\) |
| 4 | \(q^4\) | \(q^4\) |

The unconditioned total is \((1+2gq+q^2)^2\). The meeting total
is smaller by \(2(1-g^2)q^2>0\). Since both extreme numerators
are unchanged, conditioning on \(I\) strictly increases both
\(\mathbb P(M=0)\) and \(\mathbb P(M=4)\). One distribution
therefore cannot stochastically dominate the other in either direction.

This remains true for \(0<q<1\), where the exact two-spin Binder
derivative is negative. Thus a negative mean response does not imply
the stronger stochastic order. For
\(q=e^{-|x|^2/(2N^2)}\), the table is also the endpoint law of
the actual full Gaussian source conditional on all four endpoints
lying in \(\{0,x\}\). A stochastic order of the unconditioned
full Gaussian law is not refuted by this extra conditioning; the
diagnostic rules out a proof that demands the same order uniformly
after all such endpoint restrictions.

## 6. The remaining Gaussian comparison

The prior exact reduction gives, for the actual fixed Gaussian probe,

\[
\partial_{\log N}\log\mathcal B_N
=-3+\mathbb E_{4,N}(R_4/N^2)
      -2\mathbb E_{2,N}(R_2/N^2)+O(e^{-cN^2}).
\]

The quantities here are macroscopic relative endpoint averages. The
new estimates (2.2) and (3.2) exclude concentration at fixed absolute
magnitude and, more generally, every bounded-support scalar tangent;
the low-width result (4.4) determines the initial sign; the exact
diagnostics in Section 5 show why several stronger pointwise or
stochastic-order premises cannot be imported. None proves or disproves
the averaged inequality
\(\mathbb E_{4,N}R_4\le2\mathbb E_{2,N}R_2+3N^2\) at large
\(N\).

The original full-sequence normalized spin law, its non-Gaussianity,
fixed pure-power amplitude, and conformal covariance remain unresolved.
This batch provides actual uniform positive-probe fluctuation and tail estimates and
precise native diagnostics for the proposed spatial sign route, with
the scope of each conclusion separated.
