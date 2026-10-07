# Dipole comparison audit

Research date: 2026-10-08. This note audits a proposed cancellation improvement of the endpoint comparison in [critical-modulus.md](../work/critical-modulus.md). It does not repeat the replica-channel audit.

## Verdict

The proposed comparison

\[
 C_V(n)\le C a^2\sum_{\alpha,\gamma=\pm1}\alpha\gamma
 \sum_{u\in e_{\alpha x}(0),\,v\in e_{\gamma x}(n)}G_{|\kappa|}(u,v)
 \tag{1}
\]

is false with \(C=1\) as a general signed-Ising inequality, even for the actual negative-half-plane sign pattern restricted to a free transverse strip. No finite constant uniform in temperature repairs it. More strongly, for every sufficiently large fixed coupling \(\beta\), no finite \(C(\beta)\) makes (1) hold for all longitudinal separations in that strip.

These counterexamples do **not** refute (1) restricted to the exact infinite three-dimensional geometry at \(\beta_c\), nor a comparison restricted to all \(|\kappa_e|\le\beta_c\). They refute the attempt to preserve dipole signs in Newman's endpoint comparison without additional hypotheses. The established unsigned endpoint estimate remains unaffected.

## Exact geometry

Take

\[
W=\{0,1\}^2\times\mathbb Z
\]

with free transverse boundary, zero field, coupling magnitude \(\beta>0\), and the sole negative edge in each slice connecting \((1,0,z)\) to \((1,1,z)\). All longitudinal couplings are positive. This is exactly the restriction of the negative half-plane in [vector-response.md](../work/vector-response.md), not an unrelated frustrated graph. Each finite-width strip has a unique positive-temperature Gibbs state, as also follows directly from its strictly positive finite transfer matrix.

Write a slice cyclically as

\[
s=(a,b,c,d)=(\sigma_{00},\sigma_{10},\sigma_{11},\sigma_{01}),
\qquad h_\eta(s)=ab-bc+cd+da,
\qquad h_+(s)=ab+bc+cd+da.
\]

To avoid confusing a spin coordinate with the normalization, write \(A_\beta=\sinh(2\beta)/(2q)\). Then

\[
 V_x=A_\beta F,\qquad F(s)=bc+da,
\qquad D(s)=b+c-a-d.
\tag{2}
\]

The candidate right side divided by \(A_\beta^2\) is exactly \(\langle D(0)D(n)\rangle_+\), while its left side divided by the same positive factor is \(\langle F(0)F(n)\rangle_\eta\). Thus the normalization cannot repair a failure. Both means vanish. For \(F\), the gauge-corrected reflection

\[
(a,b,c,d)\mapsto(b,a,-d,-c)
\]

preserves the signed Hamiltonian and sends \(F\mapsto-F\). For \(D\), ordinary transverse reflection exchanges the two columns and changes its sign.

## Exact finite counterexample

Already the free graph \(\{0,1\}^2\times\{0,1\}\) at \(\beta=\log2\) disproves the coefficient-one formula with disjoint slice supports. Direct enumeration gives

\[
\langle F(0)F(1)\rangle_\eta=\frac{4626}{4625}>1,
\qquad
\langle D(0)D(1)\rangle_+=\frac{24576}{163285}<1.
\tag{3}
\]

This is exact rational arithmetic, with the same coupling magnitude and the prescribed sign pattern in both comparisons. The common normalization \(A_\beta^2\) cancels. The reproducible calculation is:

```python
from itertools import product
from fractions import Fraction

states = list(product((-1, 1), repeat=4))

def h(s, signed):
    a, b, c, d = s
    return a*b + (-1 if signed else 1)*b*c + c*d + d*a

def F(s):
    a, b, c, d = s
    return b*c + d*a

def D(s):
    a, b, c, d = s
    return b+c-a-d

for signed, observable in ((True, F), (False, D)):
    denominator = numerator = mean_numerator = 0
    for s, t in product(states, repeat=2):
        energy = h(s, signed) + h(t, signed)
        energy += sum(x*y for x, y in zip(s, t))
        weight = 2**(energy + 12)
        denominator += weight
        numerator += weight*observable(s)*observable(t)
        mean_numerator += weight*observable(s)
    print(signed, denominator, numerator)
    print(Fraction(mean_numerator, denominator))
    print(Fraction(numerator, denominator))
```

Executed with `uv run /tmp/gradient_strip_exact.py`. The signed denominator and numerator are \(14800000\), \(14803200\); the ferromagnetic ones are \(40821250\), \(6144000\). Both mean numerators vanish. The added 12 only converts every Boltzmann weight into an integer; it cancels from each expectation.

## Infinite-strip low-temperature proof

For either sign pattern, use the symmetric transfer matrix

\[
T_\beta(s,t)=\exp\!\left(\beta\left[
\frac{h(s)+h(t)}2+s\cdot t\right]\right).
\tag{4}
\]

Let \(\lambda_\beta\) be its Perron eigenvalue and \(p_\beta\) its positive unit eigenvector. For a diagonal observable \(O\),

\[
\langle O(0)O(n)\rangle
=(Op_\beta)^\mathsf T(T_\beta/\lambda_\beta)^nOp_\beta.
\tag{5}
\]

The transfer matrix is positive definite: it is a positive diagonal congruence of \(K_\beta^{\otimes4}\), with \(K_\beta(s,t)=e^{\beta st}\) and eigenvalues \(e^\beta\pm e^{-\beta}>0\). All its normalized spectral values lie in \((0,1]\).

In the signed case \(h_\eta\in\{-2,2\}\). Its eight ground slice configurations

\[
G=\{s:h_\eta(s)=2\}
\]

have exactly one unsatisfied plaquette bond. Their single-spin-flip graph is a cycle \(C_8\): flipping either endpoint of the unsatisfied edge moves that edge to its neighbor; traversing four such steps globally reverses the spin configuration. With \(\varepsilon=e^{-2\beta}\),

\[
e^{-6\beta}T_{\eta,\beta}
=P_G+\varepsilon A(C_8)+O(\varepsilon^2).
\tag{6}
\]

The remainder is a matrix-norm estimate in fixed dimension. The simple top eigenvalue 2 of the cycle adjacency matrix implies

\[
e^{-6\beta}\lambda_{\eta,\beta}
=1+2\varepsilon+O(\varepsilon^2),
\qquad
p_{\eta,\beta}\longrightarrow8^{-1/2}\mathbf1_G.
\tag{7}
\]

On \(G\), \(F\) takes \(+2\) twice, \(-2\) twice, and zero four times. Equations (5)–(7) give, for every fixed integer \(n\ge0\),

\[
\lim_{\beta\to\infty}\langle F(0)F(n)\rangle_\eta
=\frac18\sum_{s\in G}F(s)^2=2.
\tag{8}
\]

For the ferromagnet,

\[
e^{-8\beta}T_{+,\beta}\longrightarrow P_H,
\qquad H=\{(+,+,+,+),(-,-,-,-)\}.
\tag{9}
\]

Every limit of the Perron eigenvector is supported on \(H\), where \(D=0\). Therefore

\[
0\le\langle D(0)D(n)\rangle_+
\le\langle D^2\rangle_+\longrightarrow0.
\tag{10}
\]

This proves that no constant uniform in \(\beta\) can satisfy (1), even at the single separation \(n=1\). It also gives a transparent physical mechanism: the frustrated plaquette retains the orientation of its unsatisfied bond, whereas the ferromagnetic transverse dipole vanishes on its ground configurations.

## Fixed-temperature separation obstruction

The preceding argument strengthens from a temperature-uniform obstruction to a separation-uniform obstruction at sufficiently large fixed \(\beta\).

In the ferromagnet, let \(R\) exchange the two transverse columns. The transfer matrix commutes with \(R\); the Perron vector is \(R\)-even and \(Dp_{+,\beta}\) is \(R\)-odd. Every vector in the odd subspace vanishes on the two configurations in \(H\). Consequently (9), together with \(e^{-8\beta}\lambda_{+,\beta}\to1\), implies

\[
\left\|(T_{+,\beta}/\lambda_{+,\beta})
\big|_{R\text{-odd}}\right\|\longrightarrow0.
\tag{11}
\]

Thus, for all sufficiently large \(\beta\),

\[
\langle D(0)D(n)\rangle_+
\le\|Dp_{+,\beta}\|^2 4^{-n}.
\tag{12}
\]

In the signed model, (6)–(7) give \(T_{\eta,\beta}/\lambda_{\eta,\beta}\to P_G\) and \(Fp_{\eta,\beta}\to F\mathbf1_G/\sqrt8\), whose squared norm is 2. The spectral projection \(P_{>1/2,\beta}\) therefore has

\[
m_\beta:=\|P_{>1/2,\beta}Fp_{\eta,\beta}\|^2\longrightarrow2.
\]

For all sufficiently large fixed \(\beta\), \(m_\beta>0\) and spectral positivity gives

\[
\langle F(0)F(n)\rangle_\eta\ge m_\beta2^{-n}.
\tag{13}
\]

Equations (12)–(13) imply that their ratio is at least

\[
\frac{m_\beta}{\|Dp_{+,\beta}\|^2}\,2^n\longrightarrow\infty.
\tag{14}
\]

The denominator is strictly positive at every finite \(\beta\), since every slice configuration has positive marginal probability and \(D\) is not identically zero. Hence even a temperature-dependent finite coefficient cannot dominate all separations once \(\beta\) is sufficiently large.

## Critical qualification

The result is a rigorous obstacle to an abstract cancellation-preserving endpoint theorem. It leaves a possible estimate with extra critical, geometric, or bulk assumptions open. In particular, failure at \(\beta=\log2\) or as \(\beta\to\infty\) cannot be cited as a counterexample to the specified \(\beta_c\) three-dimensional model. No stronger spatial decay or spectral-tail improvement for that model follows from this audit.

The transfer limit and ground-state counting were independently derived by a separate analytical reviewer. An auxiliary floating-point 16-by-16 transfer computation supported the low-temperature separation mechanism; none of its output is needed for (3) or (6)–(14).

## Separated energy-dipole refinement

A distinct, stronger candidate replaces the spin endpoint dipole by the **ferromagnetic energy dipole**

\[
D_E(s)=bc-da.
\]

Its coefficient-one version is already false at separated supports for **every** \(\beta>0\), including any positive coupling at or below \(\beta_c\). More precisely, on the free cube \(\{0,1\}^2\times\{0,1\}\),

\[
\boxed{\quad
\langle F(0)F(1)\rangle_\eta
>\langle D_E(0)D_E(1)\rangle_+,
\qquad\beta>0.
\quad}
\tag{15}
\]

Both observables are centered by their respective transverse reflection symmetries. The normalizing factor \(A_\beta^2\) again cancels if it is included on both sides. This is a different comparison from (1): the right side in (15) is a covariance of edge products, not a signed sum of spin two-point functions.

For an exact proof set \(t=e^{2\beta}>1\), and multiply all configuration weights by \(e^{12\beta}=t^6\). Write

\[
\begin{aligned}
\mathcal A(t)&=t^4-2t^3+4t^2-2t+1
=(t^2-t+1)^2+t^2,\\
\mathcal B(t)&=t^4-4t^3+8t^2-4t+1
=(t-1)^4+2t^2.
\end{aligned}
\]

Summing the 256 configurations gives the scaled partition functions and correlation numerators

\[
\begin{aligned}
Z_\eta&=8t^2(t+1)^4\mathcal A(t),\\
N_\eta&=16t^2(t-1)^2(t+1)^2(t^4+1),\\
Z_+&=2(t+1)^4(t^2+1)^2\mathcal B(t),\\
N_E&=32t^4(t-1)^2(t+1)^2.
\end{aligned}
\tag{16}
\]

Thus \(\langle F(0)F(1)\rangle_\eta=N_\eta/Z_\eta\) and \(\langle D_E(0)D_E(1)\rangle_+=N_E/Z_+\). Their cross-multiplied difference factors as

\[
N_\eta Z_+-N_EZ_\eta
=32t^2(t-1)^4(t+1)^6\mathcal P(t),
\tag{17}
\]

where the explicitly positive polynomial is

\[
\mathcal P(t)
=(t-1)^2(t^8+1)+4t^2(t^6+1)+6t^4(t+1)^2>0
\qquad(t>0).
\tag{18}
\]

Equivalently, the strict difference is

\[
\frac{2(t-1)^4\mathcal P(t)}
{(t+1)^2(t^2+1)^2\mathcal A(t)\mathcal B(t)}>0.
\tag{19}
\]

In particular, its small-coupling leading term is \(16\beta^4\); both covariances have common leading term \(2\beta^2\). The failure is present arbitrarily close to zero coupling and does not depend on entering the low-temperature regime.

The exact enumeration producing (16) is independently reproducible with the earlier functions `h` and `F`, replacing the second observable by `E` and using symbolic integer powers:

```python
from itertools import product
import sympy as sym

states = list(product((-1, 1), repeat=4))
t = sym.symbols("t")

def h(s, signed):
    a, b, c, d = s
    return a*b + (-1 if signed else 1)*b*c + c*d + d*a

def F(s):
    a, b, c, d = s
    return b*c + d*a

def E(s):
    a, b, c, d = s
    return b*c - d*a

result = []
for signed, observable in ((True, F), (False, E)):
    denominator = numerator = mean_numerator = 0
    for s, u in product(states, repeat=2):
        energy = h(s, signed) + h(u, signed)
        energy += sum(x*y for x, y in zip(s, u))
        assert energy % 2 == 0
        weight = t**(energy//2 + 6)
        denominator += weight
        numerator += weight*observable(s)*observable(u)
        mean_numerator += weight*observable(s)
    assert sym.expand(mean_numerator) == 0
    result.append((sym.factor(denominator), sym.factor(numerator)))
    print(result[-1])

(Z_signed, N_signed), (Z_ferro, N_energy) = result
print(sym.factor(N_signed*Z_ferro - N_energy*Z_signed))
```

Executed with `uv run --with sympy /tmp/gradient_energy_exact.py`; the earlier execution used the equivalent sign argument \(-1,+1\) instead of `signed=True,False`.

An independent reviewer separately enumerated all 256 configurations in exact polynomial arithmetic, matched all four expressions in (16) and the factorization (17), and verified that both slice means vanish identically in both models. The review found no correction needed.

This settles the coefficient-one energy-dipole formula on finite free geometry at every positive coupling. It does not rule out an enlarged coefficient, establish a counterexample for the infinite full \(\mathbb Z^3\) critical state, or alter the critical qualification for the spin-endpoint formula (1). These three claims have different scopes.
