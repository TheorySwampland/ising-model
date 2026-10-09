# Critical zero tails under a change of Gaussian lattice phase

Unit **Ising 3.3.8**, batch 08. Author: **zeros08**.
Research date: 2026-10-09 UTC. Status: complete analytic draft for
nonauthor review. No claim of fixed pure-power normalization,
macroscopic non-Gaussianity, or physical-scale uniqueness is made.

The new estimates concern the actual critical-window roots
\(\lambda^{\rm bare}/\Gamma_L^2\), rather than the fixed bare-root
thermodynamic measure. They remove the Gaussian center, uniformly in
all real scales, at a rate summable on geometric scale sequences.
All roots in a fixed nonzero normalized window are individually
stable, including multiplicities. A separate estimate controls the
relative position of the first zero even if its normalized height
diverges. These conclusions do **not** assert that a nonzero root
remains in a fixed normalized window as \(L\to\infty\).

## 1. Model, adopted inputs, and the source correction

The complete AGENTS.md, ENTRY.md, input/problem.md and input/README.md
were read. AGENTS2.md was not read. The model is exactly the prescribed
infinite-volume critical free zero-field nearest-neighbor Ising state
\(\mu_0\) on \(\mathbb Z^3\), with dimensionless coupling \(\beta_c\).
The fixed reference normalizer is retained:

\[
 \Gamma_L^2=E_0\!\left[\sum_x\psi(x/L)\sigma_x\right]^2,
 \qquad
 X_{L,c}=\Gamma_L^{-1}\sum_xg_{L,c}(x)\sigma_x,
 \quad g_{L,c}(x)=e^{-|x-c|^2/L^2}.
 \tag{ZT1}
\]

Here \(L\ge2\) is real and initially \(c\in\mathbb R^3\).
The source \(\psi\) is the fixed reference from the earlier unit work;
no new scale-dependent field normalization is introduced. Write

\[
 F_{L,c}(z)=E_0e^{zX_{L,c}},\quad
 p_{L,c}(z)=\log F_{L,c}(z),\quad
 v_{L,c}=E_0X_{L,c}^2.
 \tag{ZT2}
\]

The logarithm will only be used on a specified common zero-free disk.
The following inputs were adopted from the completely read
[MR07 manuscript](magnetic-root-measure-batch-07.md) and its completely
read [nonauthor review](../msg/review-magnetic-root-measure-batch-07.md):

\[
 \Gamma_L^2\asymp L^3\chi_{\lfloor L\rfloor},\qquad
 0<v_*\le v_{L,c}\le v^*<\infty,\qquad
 B_{L,c}:=\sum_xg_{L,c}(x)\asymp L^3,
 \quad \chi_{\lfloor L\rfloor}\ge c_*L^{4/3}.
 \tag{ZT3}
\]

All constants here are uniform in real centers modulo \(\mathbb Z^3\).
The state is invariant under lattice translations and spin reversal.
GKS gives nonnegative ordinary spin correlations of every even order,
including repeated marks. The fixed bounded positive source has the
scalar Lee--Yang product

\[
 F_{L,c}(z)=\prod_j(1+\lambda_{L,c,j}z^2),\qquad
 \lambda_{L,c,j}>0,\qquad
 S_m(L,c):=\sum_j\lambda_{L,c,j}^m,
 \quad S_1(L,c)=v_{L,c}/2.
 \tag{ZT4}
\]

There is no Gaussian exponential at a fixed lattice source. A Gaussian
factor may appear after a scaling limit; that possibility is retained
below. The roots in ZT4 are already the **normalized** roots:

\[
 \lambda_{L,c,j}=\lambda^{\rm bare}_{L,c,j}/\Gamma_L^2.
 \tag{ZT5}
\]

The MR support/variance inequality also gives

\[
 \lambda_{L,c,1}:=\max_j\lambda_{L,c,j}
 \ge \frac{v_{L,c}^2}{4(B_{L,c}/\Gamma_L)^2}
 \ge c L^{-5/3}.
 \tag{ZT6}
\]

Only the final first-zero *relative* estimate uses this lower bound.
The compact critical-root measure and fixed-window ordered-root
estimates do not use it.

A source check changed the initially proposed route. The asserted
coupling monotonicity of all even Ursell functions in
Camia--Jiang--Newman, arXiv:2207.12247v2, uses a constrained auxiliary
inequality with the counterexample recorded in the plain unit's
`cumulant-monotonicity-audit.md`, immutable blob
`91cb708419e5b4b7b8a2ce66a79022783cfa0ce6`. That audit was read
completely, and the primary Appendix A of arXiv:2609.25348v1 and the
relevant CJN induction were checked directly. The counterexample does
not disprove coupling monotonicity itself. **Neither that monotonicity
nor Shlosman's all-order Ursell sign theorem is used anywhere in this
proof.** The positive correlations used below are ordinary GKS
correlations, not higher connected functions. The distinction removes
the disputed input rather than assuming a repair of it.

## 2. An entire function of the lattice phase

For complex center \(c=u+iw\), with real vectors \(u,w\), define

\[
 g_{L,u+iw}(x)
 =\exp\!\left[-\sum_{a=1}^3(x_a-u_a-iw_a)^2/L^2\right].
 \tag{ZT7}
\]

Thus the square is the holomorphic quadratic form, without complex
conjugation. Its modulus satisfies the exact identity

\[
 |g_{L,u+iw}(x)|=e^{|w|^2/L^2}g_{L,u}(x).
 \tag{ZT8}
\]

Gaussian summability is uniform on compact subsets of complex center
space. The random sum in ZT1, with ZT7, consequently defines an entire
function of \(c\) for every configuration, uniformly bounded on each
compact set. Its exponential and expectation are therefore entire in
\((c,z)\). For every \(n\in\mathbb Z^3\), translation invariance of
the original state gives

\[
 F_{L,c+n}(z)=F_{L,c}(z).
 \tag{ZT9}
\]

This assertion also follows for complex centers by analytic
continuation from real centers, or directly by relabeling the spins.

### Lemma ZT1: complex-center growth bound

For every complex \(z\), every real \(u,w\), and real \(L\ge2\),

\[
 \boxed{
 |F_{L,u+iw}(z)|
 \le \exp\!\left\{\frac{v^*}{2}|z|^2
                         e^{2|w|^2/L^2}\right\}.}
 \tag{ZT10}
\]

**Proof.** Put
\(b_x=\Gamma_L^{-1}\operatorname{Re}[z g_{L,u+iw}(x)]\).
Then

\[
 |F_{L,u+iw}(z)|
 \le E_0e^{\sum_xb_x\sigma_x}
 \le E_0e^{|z|e^{|w|^2/L^2}X_{L,u}}.
 \tag{ZT11}
\]

The second inequality follows by expanding the exponential into even
moments, using spin reversal, nonnegative GKS ordinary correlations,
and \(|b_x|\le |z|e^{|w|^2/L^2}g_{L,u}(x)/\Gamma_L\).
First perform this expansion for finite source support and then pass
by deterministic \(\ell^1\) convergence. It applies to arbitrary
signed real coefficients \(b\); no signed-source Lee--Yang theorem
has been used.

For the positive Gaussian source, ZT4 and
\(\log(1+s)\le s\) give
\(E_0e^{tX_{L,u}}\le e^{v_{L,u}t^2/2}\) for real \(t\).
Apply this to the last member of ZT11 and then use ZT3.
\(\square\)

Define the deterministic real-center average

\[
 \overline F_L(z)=\int_{[0,1]^3}F_{L,c}(z)\,dc,
 \qquad T_L=L\sqrt{\log L}.
 \tag{ZT12}
\]

The average is an average of generating functions; it is not
identified with the generating function of an independently
renormalized or modified lattice model.

### Theorem ZT2: a stronger center-aliasing bound

For every fixed \(A>0\), there are constants \(C_A,c_0>0\) such that

\[
 \boxed{
 \sup_{c\in\mathbb R^3,\ |z|\le A}
 |F_{L,c}(z)-\overline F_L(z)|
 \le C_Ae^{-c_0T_L},\qquad L\ge2.}
 \tag{ZT13}
\]

One may take \(c_0=\pi/(2\sqrt3)\), with a suitable \(C_A\).
More explicitly, for \(L\ge4\), the left side is at most

\[
 16\exp\!\left\{\frac{v^*A^2}{2}\sqrt L
                         -\frac\pi{\sqrt3}T_L\right\}.
 \tag{ZT14}
\]

**Proof.** Let \(\widehat F_{L,k}(z)\) be the Fourier coefficient in
the real center, with convention
\(\int_{[0,1]^3}F_{L,c}(z)e^{-2\pi i k\cdot c}\,dc\).
Entirety and period one permit shifting its contour to
\(c-i y(\operatorname{sgn}k_1,\operatorname{sgn}k_2,
\operatorname{sgn}k_3)\). A coordinate with \(k_a=0\) need not be
shifted. ZT10 gives

\[
 |\widehat F_{L,k}(z)|
 \le \exp\!\left\{\frac{v^*A^2}{2}e^{6y^2/L^2}
                                     -2\pi y|k|_1\right\}.
 \tag{ZT15}
\]

For \(y\ge1\), the sum of \(e^{-2\pi y|k|_1}\) over nonzero
integer triples is at most \(16e^{-2\pi y}\), by three geometric
series. These estimates also prove absolute convergence of the
Fourier series. Its nonzero coefficients thus bound
\(F_{L,c}-\overline F_L\) uniformly in real \(c\).

Choose

\[
 y=\frac{L\sqrt{\log L}}{2\sqrt3}.
 \tag{ZT16}
\]

For \(L\ge4\) this is at least one, and
\(e^{6y^2/L^2}=\sqrt L\). Substitution gives ZT14.
For fixed \(A\), its positive term is eventually at most half the
negative term. Increasing \(C_A\) covers the remaining compact range
\(2\le L\le L_A\), using ZT10 with \(w=0\).
\(\square\)

The improvement comes from the growing complex-center strip in ZT16.
A strip of width only a fixed multiple of \(L\) would give an
\(e^{-cL}\) bound. This calculation uses the genuine critical
variance upper bound in ZT3 to pay the growth on the shifted contour.

## 3. Root power sums on a common zero-free disk

Set

\[
 K=v^*/2,\qquad s_*=v_*/2>0,\qquad r=(4K)^{-1/2}.
 \tag{ZT17}
\]

Every root satisfies \(0<\lambda_{L,c,j}\le K\), and
\(s_*\le S_1(L,c)\le K\). For \(|z|\le r\), the principal
logarithms of the factors in ZT4 define the unique analytic
\(p_{L,c}\) with \(p_{L,c}(0)=0\), and

\[
 |p_{L,c}(z)|
 \le\frac{|z|^2S_1(L,c)}{1-K|z|^2}\le\frac13,
 \qquad |F_{L,c}(z)-1|\le e^{1/3}-1<\frac25.
 \tag{ZT18}
\]

The logarithm is uniformly Lipschitz, with constant less than two,
on this last disk about one. ZT13, applied to pairs of centers,
therefore gives constants \(C,c>0\) such that

\[
 \sup_{c,c'\in\mathbb R^3,\ |z|\le r}
 |p_{L,c}(z)-p_{L,c'}(z)|\le\varepsilon_L,
 \qquad \varepsilon_L=Ce^{-cT_L}.
 \tag{ZT19}
\]

The same bound holds against the average of \(p\). This average is
not the logarithm of \(\overline F_L\), and the proof does not
interchange those two operations.

The normally convergent root expansion on the common disk is

\[
 p_{L,c}(z)=\sum_{m\ge1}\frac{(-1)^{m-1}}m
                              S_m(L,c)z^{2m}.
 \tag{ZT20}
\]

Cauchy's coefficient inequality yields, **for every integer
\(m\ge1\)**,

\[
 \boxed{
 |S_m(L,c)-S_m(L,c')|
 \le m(4K)^m\varepsilon_L.}
 \tag{ZT21}
\]

The constants in \(\varepsilon_L\) do not depend on \(m\).
Although the right side eventually grows with order, its uniform
dependence permits the increasing orders used below. No exchange of
a physical-scale limit with an uncontrolled cumulant-order limit is
being made.

## 4. A complete critical-window root-measure estimate

Define a probability measure on \([0,K]\) by weighting each root by
its contribution to the zero-field variance:

\[
 \Pi_{L,c}=rac1{S_1(L,c)}
                      \sum_j\lambda_{L,c,j}\delta_{\lambda_{L,c,j}}.
 \tag{ZT22}
\]

This is an auxiliary probability measure. Dividing its total mass
does not replace the field normalizer \(\Gamma_L\) in ZT1. At a
finite scale it has no atom at zero, but such an atom is explicitly
allowed in a subsequent weak limit. The center dependence is a
measurable kernel: MR24's compact resolvent argument applies after
the deterministic rescaling by \(\Gamma_L^2\), or ZT20--ZT21 and
polynomial determination directly give weak continuity here.

Use the ordinary Wasserstein distance \(W_1\) between probability
measures on this compact real interval, with cost \(|\lambda-\lambda'|\).

### Theorem ZT3: normalized moving-tail measure stability

There is a constant \(C\), depending only on the fixed source and
the adopted critical-state bounds, such that

\[
 \boxed{
 \sup_{c,c'}W_1(\Pi_{L,c},\Pi_{L,c'})
 \le \frac{C}{L\sqrt{\log L}},\qquad L\ge2.}
 \tag{ZT23}
\]

The same bound holds against the deterministic average
\(\overline\Pi_L=\int_{[0,1]^3}\Pi_{L,c}\,dc\).
It concerns roots at \(\lambda^{\rm bare}\asymp\Gamma_L^2\)
and includes the variance mass that may escape toward normalized
zero. It does not prove convergence as the physical scale changes.

### A polynomial approximation lemma used in the proof

For every real function \(f\) on \([0,1]\) with Lipschitz constant
one and \(f(0)=0\), and integer \(n\ge2\), there is a polynomial
\(P_n(x)\) of degree \(d\le2(n-1)\) such that

\[
 \|P_n-f\|_\infty\le C/n,
 \qquad \sum_{j=0}^d|[x^j]P_n|\le C7^d.
 \tag{ZT24}
\]

Here is a direct proof, to keep the approximation and its coefficient
cost auditable. Put \(H(t)=f((1+\cos t)/2)\). It is even and
\(2\pi\)-periodic, bounded in absolute value by one, with Lipschitz
constant at most one. Convolve it on the circle with the normalized
nonnegative trigonometric polynomial

\[
 J_n(t)=a_n\left(\frac{\sin(nt/2)}{\sin(t/2)}\right)^4,
 \qquad \int_{-\pi}^{\pi}J_n(t)\,dt=1.
 \tag{ZT25}
\]

Its degree is \(2(n-1)\). For \(|t|\le\pi\), the fourth power
is at most \(C\min(n^4,|t|^{-4})\); its integral is at least
\(cn^3\), by restricting to \(|t|\le1/n\). It follows that

\[
 \int_{-\pi}^{\pi}|t|J_n(t)\,dt\le C/n.
 \tag{ZT26}
\]

Consequently the convolution approximates \(H\) within \(C/n\).
It is even, has sup norm at most one, and has a cosine expansion of
degree \(d\), with constant coefficient at most one in magnitude
and every other coefficient at most two. Replace \(\cos(kt)\)
by the Chebyshev polynomial \(T_k(2x-1)\). The coefficient
\(\ell^1\) norms of these shifted polynomials satisfy

\[
 A_0=1,\quad A_1=3,\quad A_{k+1}\le6A_k+A_{k-1},
 \quad A_k\le7^k,
 \tag{ZT27}
\]

by their recurrence. Summing the cosine coefficients proves ZT24.
This proof uses only the displayed positive kernel and elementary
trigonometric and polynomial identities.

### Proof of Theorem ZT3

First rescale \(\lambda\) to \(x=\lambda/K\in[0,1]\), and
let \(P_{L,c}\) be the resulting probability measure. Its
degree-\(j\) moment is

\[
 \int x^j P_{L,c}(dx)=
                  \frac{S_{j+1}(L,c)}{K^jS_1(L,c)}.
 \tag{ZT28}
\]

Using ZT21 for \(m=j+1\) and \(m=1\), and
\(S_{j+1}\le K^jS_1\), gives

\[
 \left|\int x^j(P_{L,c}-P_{L,c'})(dx)\right|
 \le C(j+1)4^{j+1}\varepsilon_L,
 \qquad j\ge0.
 \tag{ZT29}
\]

The actual difference at \(j=0\) is zero. For a polynomial from
ZT24, its integral difference is at most

\[
 C(d+1)28^{d+1}\varepsilon_L.
 \tag{ZT30}
\]

Take \(n\) to be a sufficiently small fixed multiple of \(T_L\),
rounded down. In view of ZT19, the term in ZT30 is exponentially
small in \(T_L\), while the approximation error in either measure
is \(O(T_L^{-1})\). The Kantorovich dual formula on a compact
interval permits taking the supremum over Lipschitz-one \(f\) with
\(f(0)=0\); hence \(W_1(P_{L,c},P_{L,c'})\le C/T_L\).
The finitely bounded range where the chosen integer is below two
is absorbed in \(C\). Rescaling back to \([0,K]\) proves ZT23.
Integrating the same dual inequalities in \(c'\) proves the bound
against the averaged probability measure. \(\square\)

For clarity, this is a distance between probability measures, so no
equal-mass condition has been omitted. The unnormalized variance
measure \(\mu_{L,c}=\sum_j\lambda_{L,c,j}\delta_{\lambda_{L,c,j}}\)
has mass \(S_1(L,c)\), which need not be exactly center-independent.
For any bounded Lipschitz \(h\) on \([0,K]\), the same proof gives
the useful finite-measure form

\[
 \left|\int h\,d(\mu_{L,c}-\mu_{L,c'})\right|
 \le \frac C{T_L}\operatorname{Lip}(h)
                         +C\varepsilon_L\|h\|_\infty.
 \tag{ZT31}
\]

The second term explicitly pays the mass difference from ZT21.

## 5. Individual ordered roots in the critical moving tail

Arrange normalized roots in nonincreasing order, with multiplicity:
\(\lambda_{L,c,1}\ge\lambda_{L,c,2}\ge\cdots>0\).
One may append zeros if a family has only finitely many roots; none
of the argument relies on an a priori infinite count. Write

\[
 N_{L,c}=\sum_j\delta_{\lambda_{L,c,j}},\qquad
 N_{L,c}(E)=L^3\nu_{L,c}(\Gamma_L^2E).
 \tag{ZT32}
\]

The equality is the exact MR bare-to-normalized counting convention.
The counting measure may have infinite mass near zero but is finite
on every interval bounded away from zero.

### Theorem ZT4: root-by-root phase stability, allowing multiplicities

For every \(a>0\), there are \(C_a,L_a<\infty\) such that, for
all real \(L\ge L_a\), all real centers \(c,c'\), and every index
\(j\) satisfying
\(\max(\lambda_{L,c,j},\lambda_{L,c',j})\ge a\),

\[
 \boxed{
 |\lambda_{L,c,j}-\lambda_{L,c',j}|
                    \le \frac{C_a}{L\sqrt{\log L}}.}
 \tag{ZT33}
\]

No simplicity, spectral separation, or derivative of an individual
zero is assumed. In bare coordinates the right side is multiplied
by \(\Gamma_L^2\), so this statement is directly about the moving
tail requested in the research task.

**Proof.** For a threshold \(u\ge a\) and
\(0<\delta\le a/2\), let \(f_{u,\delta}\) be zero on
\([0,u-\delta]\), linear from zero to one on
\([u-\delta,u]\), and one above \(u\). Define
\(h(\lambda)=f_{u,\delta}(\lambda)/\lambda\) for
\(\lambda>0\), and \(h(0)=0\). This is a bounded Lipschitz
function, vanishing below a positive cutoff, with

\[
 \|h\|_\infty\le2/a,\qquad
 \operatorname{Lip}(h)\le4/(a\delta).
 \tag{ZT34}
\]

Apply ZT31 and note the exact identity
\(\int h\,d\mu_{L,c}=\int f_{u,\delta}\,dN_{L,c}\).
Uniformly in the threshold, the resulting difference is bounded by
\(C_a/(\delta T_L)\), after enlarging \(C_a\) for the
exponentially small mass term. Choose
\(\delta=D_a/T_L\), with \(D_a\) large enough that this error
is less than \(1/2\), and then choose \(L_a\) so that
\(\delta\le a/2\).

Of the two roots with the same index, call the larger one
\(u=\lambda_{L,c,j}\), relabeling the centers if necessary.
Then

\[
 j\le\int f_{u,\delta}\,dN_{L,c}
 <\int f_{u,\delta}\,dN_{L,c'}+\frac12
 \le N_{L,c'}((u-\delta,K])+\frac12.
 \tag{ZT35}
\]

The last count is an integer, so it is at least \(j\).
Consequently \(\lambda_{L,c',j}>u-\delta\), which proves the
claim. Repeated roots have simply been counted with their
multiplicity at the same threshold. \(\square\)

This use of integer counts improves upon a generic weak-measure
statement. It still supplies no lower bound on the number of roots
above a fixed \(a>0\). If all normalized roots approach zero, ZT33
may eventually have no such indices; that behavior has not been
excluded here.

## 6. The first zero without a non-Gaussian floor

The moving-window estimate ZT33 only controls roots above a fixed
positive cutoff. ZT6 permits a separate comparison of the first
root at *all* critical scales.

### Theorem ZT5: relative first-zero center error

There is a constant \(C\) such that, for all real \(L\ge2\),

\[
 \boxed{
 \sup_{c,c'}\left|\log
       \frac{\lambda_{L,c,1}}{\lambda_{L,c',1}}\right|
 \le C\frac{(\log L)^{3/2}}L.}
 \tag{ZT36}
\]

If \(\widehat\alpha_{1,L,c}=\lambda_{L,c,1}^{-1/2}\) is the
first positive zero height of the normalized source, the same
bound, with half the constant, holds for its logarithmic ratio.
The relative comparison also holds for the bare first zero, since
\(\widehat\alpha_{1,L,c}=\Gamma_L\alpha^{\rm bare}_{1,L,c}\)
and \(\Gamma_L\) is common to all centers.

**Proof.** For any positive summable root family and \(m\ge1\),

\[
 \lambda_1^m\le S_m\le S_1\lambda_1^{m-1}.
 \tag{ZT37}
\]

Thus \(\log S_m=m\log\lambda_1+\log A_m\), where
\(1\le A_m\le S_1/\lambda_1\). By ZT6 and ZT17,

\[
 0\le\log A_m\le C+\frac53\log L,
 \qquad S_m\ge(c_*L^{-5/3})^m.
 \tag{ZT38}
\]

Take

\[
 m=m(L)=\left\lfloor a\frac{L}{\sqrt{\log L}}\right\rfloor
 \tag{ZT39}
\]

for a sufficiently small fixed positive \(a\). This integer is
at least one for large \(L\). ZT21 and ZT38 imply

\[
 \frac{|S_m(L,c)-S_m(L,c')|}
           {\min\{S_m(L,c),S_m(L,c')\}}
 \le C m\exp\!\left[-cT_L+
        m\left(\frac53\log L+C\right)\right].
 \tag{ZT40}
\]

For sufficiently small \(a\), the right side is at most
\(Ce^{-cT_L/2}\). The logarithmic difference of the two power sums
is then bounded by twice this quantity. Subtract their two ZT37
representations, use the interval for \(\log A_m\) in ZT38, and
divide by \(m\). This gives

\[
 \left|\log\frac{\lambda_{L,c,1}}{\lambda_{L,c',1}}\right|
 \le \frac{C+\frac53\log L+Ce^{-cT_L/2}}{m(L)}
 \le C\frac{(\log L)^{3/2}}L.
 \tag{ZT41}
\]

The compact remaining scale range is covered using the uniform
upper root bound \(K\) and lower bound in ZT6. This avoids an
assumption about simple first zeros, or about a gap between the
first two roots. \(\square\)

The proof also gives an explicit high-order recovery of the edge:
with the increasing order in ZT39,

\[
 \left|\frac1{m(L)}\log S_{m(L)}(L,c)
                       -\log\lambda_{L,c,1}\right|
 \le C\frac{(\log L)^{3/2}}L.
 \tag{ZT42}
\]

This is a quantitative finite-scale assertion. Convergence of
every *fixed* cumulant order alone does not justify substituting
the growing order \(m(L)\) into an unproved full-sequence limit.

## 7. The actual cross-scale consequence and the remaining estimate

Let

\[
 e_L(c)=\log\widehat\alpha_{1,L,c}
                         -\log\widehat\alpha_{1,L,0}.
 \tag{ZT43}
\]

ZT36 proves
\(|e_L(c)|\le C(\log L)^{3/2}/L\), uniformly in phase. For
any \(b>1\) and any endpoint phases \(c,c'\), the genuine first-zero
dilation cocycle obeys

\[
 \begin{aligned}
 &\left|\left(\log\frac{\widehat\alpha_{1,bL,c'}}
                              {\widehat\alpha_{1,L,c}}\right)
       -\left(\log\frac{\widehat\alpha_{1,bL,0}}
                              {\widehat\alpha_{1,L,0}}\right)\right|\\
 &\hspace{25mm}\le C\left\{\frac{(\log L)^{3/2}}L+
                    \frac{(\log(bL))^{3/2}}{bL}\right\}.
 \end{aligned}
 \tag{ZT44}
\]

Along \(L_j=b^jL_0\), these phase errors have a finite sum,
uniformly over all phase schedules. The root-measure errors in
ZT23 and the fixed-window ordered-root errors in ZT33 are also
summable along the same scales. For a consistent sequence of
endpoint phases, the *signed* sum of the differences in ZT44
telescopes exactly to \(e_{L_n}(c_n)-e_{L_0}(c_0)\); its
absolute-value bound uses only those two endpoints.

These are estimates on the unchanged original model. They pay the
lattice-phase contribution to a critical root-scale comparison and
make a varying choice of Gaussian center harmless for an eventual
selection argument. The unresolved term is now explicitly the
fixed-phase physical dilation

\[
 \log\frac{\widehat\alpha_{1,bL,0}}
                    {\widehat\alpha_{1,L,0}},
 \quad\text{and, for the full scalar law, the evolution of }
        (v_{L,0},\Pi_{L,0})\text{ with }L.
 \tag{ZT45}
\]

No new estimate on the sign or summability of ZT45 has been proved.
In particular a phase bound does not imply a pure power or a
constant amplitude in \(\Gamma_L\), does not force a nonzero
normalized root, and does not select the fixed-phase root measure.
It cannot by itself imply mixed Schwartz-moment convergence,
Euclidean invariance, clustering, or full Möbius covariance.

One can see the possible Gaussian endpoint directly. The identity

\[
 p_{L,c}(z)=S_1(L,c)\int_{[0,K]}
       \frac{\log(1+\lambda z^2)}\lambda\,\Pi_{L,c}(d\lambda)
 \tag{ZT46}
\]

uses the continuous extension \(z^2\) at \(\lambda=0\), on the
common disk and also for real \(z\). A limiting atom of \(\Pi\)
at zero supplies a quadratic Gaussian term. ZT23 allows that atom;
it only shows that changing the lattice phase cannot change its
weight appreciably at a given large scale. A uniform root at
\(\lambda\ge a>0\), or an equivalent non-Gaussian defect floor,
still requires a separate original-model argument.

## 8. Reading scope and reproducibility

The accepted MR07 proof was read completely: 36,456 bytes / 858 LF,
SHA256 `b4afecbf15e2514287426080bbbbb5dced09df8aa6b3e6bd81ed701fd773f9e3`.
Its formal review was read completely: 23,923 bytes / 507 LF,
SHA256 `b01f1166d38dbe44ce868a63d6f29fd0ff4b47b23e0935d462a54382be44aa21`.
Those reads supply the model, root convention, reference-variance
comparison, and support/variance lower bound. They are not counted
as a new independent reproof of all antecedent literature.

The first 260 lines of MD06 were inspected while testing whether a
new magnetic-response estimate was already present. Its strict
sixth/fourth elasticity and source-separation budget are not
premises of the present proof. A targeted read of the older
`uniqueness-mechanism.md` supplied the established DSS fourth
matrix interface and the source-caution context, but none of its
higher signed-direction candidates is used here.

The actual primary-source checks and stopped alternatives are in
[zeros-attempts-batch-08.md](../msg/zeros-attempts-batch-08.md).
No mathematical program was run, and no old checker was rerun.
The new proof is analytic: the Gaussian complex-center bound,
Fourier contour estimate, common zero-free disk, polynomial
approximation, integer root count, and high-order first-edge
estimate are all displayed above. A complete nonauthor review is
required before treating this draft as an accepted batch result.
