# A finite planar twist has area-order statistical separation

Research date: 2026-10-08. Unit **Ising 3.3.1**. The original state in
this note is the critical zero-field nearest-neighbor free state on
the full cubic lattice. The second state changes only the signs of
a fixed finite set of planar crossing bonds. These spin laws are
distinct from the bulk-source and plane-source current-component
laws used in our contact-count problem.

The peer prism theorem at
[047b2744](https://github.com/TheorySwampland/ising-model/blob/047b2744f581ba861fe41424c559588792a20d72/research/critical-3d-ising-conformal-limit-defect/work/planar-prism-bound.md)
gives a near-perimeter upper bound on the twist free energy. The
[independent intake](defect-047b-scope-audit.md)
already derived the area-order full-spin KL consequence K1–K2.
The present note adds an exact affinity formula through the
bond-deleted model. It proves exponential decay of the full-spin
Hellinger affinity and total variation tending to one for growing
square patches. No critical exponent or field-limit premise is used.

## 1. Fixed finite patch and the exact laws

Write \(\beta=\beta_c>0\). For a finite set \(S\subset\mathbb Z^2\),
let \(E_S\) be the bonds from \((0,y,z)\) to \((1,y,z)\),
\((y,z)\in S\), and put

\[
 A=|S|,\qquad T_S=\sum_{e\in E_S}\sigma_e,
 \qquad \sigma_{\{x,y\}}=\sigma_x\sigma_y.
\]

In a finite containing free box, denote by \(Z_+\), \(Z_S\) and
\(Z_0\) the partition functions with these bonds respectively at
coupling \(\beta\), \(-\beta\), and zero. Every other bond remains
at \(\beta\). Set

\[
 F_S=\log Z_+-\log Z_S,
 \qquad F_{0,S}=\log Z_+-\log Z_0.                  \tag{TA1}
\]

At fixed \(S\), the insertions \(e^{-2\beta T_S}\) and
\(e^{-\beta T_S}\) are bounded above and below by strictly positive
constants. Local free-state convergence therefore defines both ratios
and the compatible reweighted infinite-state laws. In particular,

\[
 \frac{d\mu^S}{d\mu^+}
   =e^{-2\beta T_S+F_S},\qquad
 \frac{d\mu^{0,S}}{d\mu^+}
   =e^{-\beta T_S+F_{0,S}}.                        \tag{TA2}
\]

The logarithms of these densities are bounded cylinder functions.
All identities below first hold in finite boxes and then in these
full-spin laws at each fixed \(S\). There is no interchange of a
growing-patch limit with an infinite-volume derivative.

The high-temperature expansion gives \(Z_S\le Z_+\): its even-subgraph
sum has the same absolute edge activities and possible negative
signs, while all terms of the positive reference are nonnegative.
The spin partition function is strictly positive. Thus \(F_S\ge0\),
also after fixed-patch exhaustion.

## 2. The deletion cost is extensive

In a fixed box, put the common coupling of all bonds in \(E_S\)
equal to \(k\in[0,\beta]\), keeping all other couplings at \(\beta\).
Every model in this interpolation is ferromagnetic. GKS comparison
with a single isolated bond gives

\[
 \tanh k\le \langle\sigma_e\rangle_k\le1
 \quad(e\in E_S),\qquad
 \frac{d}{dk}\log Z(k)=\sum_{e\in E_S}
                         \langle\sigma_e\rangle_k.
\]

Integration from zero to \(\beta\), followed by the fixed-patch
endpoint limit, yields

\[
 A\log\cosh\beta\le F_{0,S}\le\beta A.             \tag{TA3}
\]

No susceptibility estimate, thermal cumulant monotonicity, or
signed correlation inequality enters TA3. In particular this is
not a deletion bound inferred from the twist free energy.

## 3. Exact affinity and quantitative separation

Use the affinity convention

\[
 \mathfrak a_S=\int\sqrt{d\mu^+\,d\mu^S}
              =E_{\mu^+}\sqrt{d\mu^S/d\mu^+}.
\]

TA2 identifies its intermediate coupling as exactly zero on
\(E_S\), so

\[
 \boxed{\mathfrak a_S=e^{-F_{0,S}+F_S/2}.}          \tag{TA4}
\]

This is an identity for the same complete spin configuration
space, not for an allocation marginal or a current record.
Combining TA3 with \(F_S\ge0\) gives

\[
 e^{-\beta A}\le\mathfrak a_S
 \le \exp[-A\log\cosh\beta+F_S/2].                \tag{TA5}
\]

An upper bound in TA5 can exceed one for a small patch; the identity
still gives \(\mathfrak a_S\le1\). The useful conclusion is its
large-square behavior.

The independently reconstructed peer prism theorem gives, for nonempty
\(S\),

\[
 0\le F_S\le\beta K_{\rm IR} P
             [3+\log(1+2A/P)],
 \qquad P=|\partial_{\mathrm e}S|.                \tag{TA6}
\]

The empty patch has \(F_S=F_{0,S}=0\) and \(\mathfrak a_S=1\);
it is not inserted into the ratio \(A/P\).

For an \(N\times N\) square, \(A=N^2\), \(P=4N\), whence

\[
 \mathfrak a_{S_N}
 \le\exp\{-N^2\log\cosh\beta
        +2\beta K_{\rm IR}N[3+\log(1+N/2)]\}.
                                                               \tag{TA7}
\]

In particular, for all sufficiently large \(N\),

\[
 \mathfrak a_{S_N}\le
       e^{-\frac12(\log\cosh\beta)N^2}.           \tag{TA8}
\]

With total variation defined as the supremum over events,
\(1-\|\mu-\nu\|_{\rm TV}=\int\min(d\mu,d\nu)
\le\int\sqrt{d\mu\,d\nu}\). Therefore

\[
 \|\mu^+-\mu^{S_N}\|_{\rm TV}
       \ge1-\mathfrak a_{S_N}\longrightarrow1.    \tag{TA9}
\]

Equivalently the order-one-half Renyi divergence is
\(-2\log\mathfrak a_S=2F_{0,S}-F_S\), with an area-order lower
bound on square patches. The finite-patch laws remain mutually
absolutely continuous for every fixed \(N\).

## 4. The KL direction and the count-law boundary

The earlier independent intake's K1–K2 follows directly from TA2:

\[
 D(\mu^+\Vert\mu^S)
       =2\beta E_{\mu^+}T_S-F_S
       =2\beta g_{\rm nn}A-F_S,                  \tag{TA10}
\]

where \(g_{\rm nn}\) is the original common nearest-neighbor
correlation. GKS gives \(g_{\rm nn}\ge\tanh\beta>0\). The same
square bound consequently gives

\[
 \frac{D(\mu^+\Vert\mu^{S_N})}{N^2}
       \longrightarrow2\beta g_{\rm nn}>0.       \tag{TA11}
\]

TA7–TA9 strengthen this full-spin scope statement: near-perimeter
twist free energy is compatible with exponential decay of affinity
and almost complete statistical separation. Free energy cannot
be substituted for KL or for a small likelihood budget.

For a common measurable map, data processing decreases KL and
increases affinity. None of the lower bounds here gives a lower
bound on the KL of an arbitrary marginal. Moreover no common
pushforward identifying these twist spin laws with the original
\(Q_{uv}\) and \(Q_p\) current-count laws has been established.
This note neither disproves nor proves the dense-count entropy
premise. It motivates using the peer's **ordinary undefected**
allocation connector certificate for a positive fourth response,
with its separate actual source law and original variance retained.
All original O1–O5 remain open.

## Evidence and review scope

The full prism author and companion report at 047b were read by
the coordinator and the independent geometry reader. The latter
reconstructed the normalized coupled-reference comparison, paired
edge factor, finite prism and collar, mirror distances, optimization
and endpoint limit. Its K1–K2 calculation is credited above.
TA3–TA5 and TA7–TA9 are elementary finite-spin consequences
derived here. The [source record](../input/sources/finite-twist-affinity-obstruction.json)
binds the exact inputs and separate final independent review.
There is no new numerical test or claim of a new Ising correlation
inequality.
