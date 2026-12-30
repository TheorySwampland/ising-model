# The raw translation contact score has no finite local stress primitive

Written 2026-10-06. This note identifies the exact translation-orbit class of the normalized DLR contact density relevant to the spin-flip Ward construction. For every positive nearest-neighbor coupling, its quartic part has a nonzero component in the minimal polar sector from [the virial audit](virial-source-audit.md). Consequently that raw density is not the lattice divergence of any finite local tensor. This is an obstruction to one exact microscopic construction, not to a renormalized continuum stress tensor or to conformal invariance.

The read-only baseline is 21bffd256553e5c1d07b0ba5a71c80418b238a84. The starting Ward identity and its contact nature already occur in the original unit's [lattice-ward-route.md](https://github.com/TheorySwampland/ising-model/blob/21bffd256553e5c1d07b0ba5a71c80418b238a84/research/critical-3d-ising-conformal-limit/work/lattice-ward-route.md), (1)–(3), (11)–(12). Its coefficient formula (UV1), specialized to a constant translation row with zero row sum and diagonal, already exhibits a unique degree-six orbit with coefficient \(-S^4A_{xz}/2\). Together with the translation-orbit criterion, that prior calculation also implies raw nondivergence. The normalized DLR score is distinguished from a limiting random field in the peer [dlr-score-structure.md](https://github.com/TheorySwampland/ising-model/blob/21bffd256553e5c1d07b0ba5a71c80418b238a84/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/dlr-score-structure.md). The additional content here is the longitudinal hard-spin simplification and the exact projection onto the minimal degree-four polar sector, directly linking the actual Ward score to this unit's \(V_i\). No first discovery of the raw ultraviolet obstruction is claimed.

## 1. Exact contact identity and normalization

Work at an interior site of the nearest-neighbor cubic Ising model, with finite coupling \(\beta\ge0\), zero external field, and arbitrary Gibbs boundary condition outside the local star. Put

\[
H_x=\beta\sum_{y\sim x}\sigma_y,\qquad
m_x=\tanh H_x,\qquad
R_x=\frac{\sigma_x-m_x}{1-m_x^2}.
\]

Every local observable has a unique multilinear representation \(F=F_0+\sigma_xF_1\), with \(F_0,F_1\) independent of \(\sigma_x\). Denote \(F_1=\partial_xF\). Conditional on all spins other than \(\sigma_x\),

\[
\mathbb E[R_xF\mid\sigma_{\ne x}]=\partial_xF.
\tag{1}
\]

Indeed the conditional expectation of \(\sigma_x-m_x\) is zero and that of \((\sigma_x-m_x)\sigma_x\) is \(1-m_x^2\).

Define

\[
\eta_{x,i}=\sigma_{x+e_i}-\sigma_{x-e_i},\qquad
J_i(x)=R_x\eta_{x,i}.
\]

Since \(\eta_{x,i}\) does not depend on \(\sigma_x\), (1) gives

\[
\boxed{\mathbb E[J_i(x)F]=\mathbb E[\eta_{x,i}\partial_xF].}
\tag{2}
\]

For a spin product with distinct labels, this vanishes unless its set includes \(x\). At an included label it replaces that spin by the difference of its two neighbors, with repeated labels subsequently canceled. This is a precise contact identity; it says nothing by itself about the sum of these contacts after continuum normalization.

The flip ratio is \(q_x=e^{-2\sigma_xH_x}\), and

\[
R_x=\frac12\sigma_x(1+q_x).
\tag{3}
\]

Thus \(J_i(x)\) is exactly the local score in the inherited Ward identity with the row \((A\sigma)_x=\eta_{x,i}\). For the central physical derivative \((\sigma_{x+e_i}-\sigma_{x-e_i})/(2a)\), the full constant-translation score is \((2a)^{-1}\sum_xJ_i(x)\), away from the explicit cutoff terms. The factor \(2\) is retained.

## 2. A hard-spin cancellation removes the longitudinal factors

Translate the center to zero and write \(p=e_i\), \(m=-e_i\). Put \(C=\cosh(2\beta)\) and \(S=\sinh(2\beta)\). The six-factor expansion of \(q_0\) is

\[
q_0=\prod_{y\sim0}(C-S\sigma_0\sigma_y).
\]

The two longitudinal factors simplify exactly:

\[
(\sigma_p-\sigma_m)
(C-S\sigma_0\sigma_p)(C-S\sigma_0\sigma_m)
=\sigma_p-\sigma_m.
\tag{4}
\]

The mixed term vanishes because
\((\sigma_p-\sigma_m)(\sigma_p+\sigma_m)=0\), and the remaining coefficient is \(C^2-S^2=1\).

Let \(\mathcal T_i=\{\pm e_j:j\ne i\}\), the four transverse neighbors, and let
\(E_k(\mathcal T_i)=\sum_{A\subset\mathcal T_i,\ |A|=k}\sigma_A\).
Then

\[
\boxed{
J_i(0)=\frac12\sigma_0(\sigma_p-\sigma_m)
\left[1+\prod_{y\in\mathcal T_i}(C-S\sigma_0\sigma_y)\right].
}
\tag{5}
\]

Its degree-two, degree-four, and degree-six Walsh parts are respectively

\[
\begin{aligned}
J_i^{(2)}
&=\frac{1+C^4}{2}\sigma_0(\sigma_p-\sigma_m)
-\frac{C^3S}{2}(\sigma_p-\sigma_m)E_1,\\
J_i^{(4)}
&=\frac{C^2S^2}{2}\sigma_0(\sigma_p-\sigma_m)E_2
-\frac{CS^3}{2}(\sigma_p-\sigma_m)E_3,\\
J_i^{(6)}
&=\frac{S^4}{2}\sigma_0(\sigma_p-\sigma_m)E_4.
\end{aligned}
\tag{6}
\]

These are exact hard-spin identities at every finite \(\beta\). No Taylor expansion of a rough field is involved.

## 3. The protected tetrahedral component

Recall the quotient of finite local spin observables by finite translation differences,

\[
\mathcal P/\mathcal D,\qquad
\mathcal D=\operatorname{span}\{\tau_zF-F\}.
\]

Its independent coordinates are the sums of Walsh coefficients in each translation orbit. This algebraic statement and the minimal polar degree-four sector were proved in [virial-source-audit.md](virial-source-audit.md), Propositions 1–3.

For \(s\in\{\pm1\}^3\), let

\[
A_s=\{0,s_1e_1,s_2e_2,s_3e_3\},\qquad
V_i=\sum_s s_i\sigma_{A_s}.
\]

The part of \(E_2(\mathcal T_i)\) taking one neighbor in each of the two transverse directions gives exactly

\[
\frac{C^2S^2}{2}V_i
\tag{7}
\]

inside (6). No other term of \(J_i\) belongs to one of these eight translation orbits:

1. The other centered degree-four terms use an opposite transverse pair. Their support has a pair at Euclidean distance \(2\), whereas the distances within a tetrahedral star are \(1\) and \(\sqrt2\).
2. The noncentered degree-four terms use four neighbors, all in one bipartite class. A star has three vertices in one class and one in the other. Translation can exchange the classes but cannot change this count pattern.
3. Terms of degrees two and six have different support cardinalities.

The stars themselves lie in distinct translation orbits: their centroids are \(s/4\), so an integer translation identifying \(A_s,A_t\) would have displacement \((t-s)/4\), forcing \(s=t\).

Consequently the projection onto these eight quotient coordinates is

\[
\boxed{
[J_i]_{A_s}=\frac{C^2S^2}{2}s_i.
}
\tag{8}
\]

For \(\beta>0\), its coefficient is strictly positive. The three classes \([J_i]\) are linearly independent, since \(\sum_i b_is_i=0\) for all sign vectors implies \(b_i=0\).

**Finite-local stress obstruction.** For \(\beta>0\), there are no finite local observables \(T_{ji}\), of any finite support or Walsh degree, such that the pointwise hard-spin identity

\[
J_i=\sum_{j=1}^3(\tau_{e_j}-I)T_{ji}
\tag{9}
\]

holds. Every right side has zero orbit sums; (8) does not. This conclusion allows arbitrary tensor coefficients and does not presuppose tensor symmetry, improvement rules, or a scaling dimension. Every function of finitely many hard spins is a finite Walsh polynomial, so enlarging that local class introduces no loophole.

At \(\beta=0\), \(S=0\), and \(J_i=\sigma_0(\sigma_{e_i}-\sigma_{-e_i})\) is a bilinear translation difference, as expected. The obstruction is produced by the interacting local conditional law.

## 4. What the obstruction permits

Equation (2) remains exact in the actual critical free state by its one-site Gibbs specification. Equation (8) also applies there because \(\beta_c>0\). Nevertheless an identity valid only modulo contact insertions, a nonlocal primitive, or a renormalized continuum stress tensor is not excluded by (9). Nor does the theorem classify all OS local operators.

The raw score is contact-supported in separated correlations but algebraically nontrivial modulo spatial divergences. These two facts are compatible. Vanishing away from the central spin is a conditional-expectation property of the Gibbs law; a finite local divergence is an identity of spin functions on all configurations. Conflating these two quotients would incorrectly remove the quartic sector.

The original Ward route already proves large microscopic fluctuations for this raw score, and its protected degree-six coefficient also detects nondivergence. The present calculation locates that obstruction already in the lowest possible nontrivial even polar degree, with the explicit coefficient (8). Any stress construction using this score must make a stated additional operation—such as a controlled scale-dependent projection or contact renormalization—and prove its inserted Ward limit. A finite local improvement changes only a divergence and cannot remove (8).

The companion [Boolean Ward consistency note](boolean-ward-consistency.md) studies the signed-generator algebra instead. Its small smeared commutator error is compatible with the present finite-local obstruction; algebraic consistency alone does not make the conformal response vanish.

## 5. Exact finite verification

[check_boolean_ward_structure.py](../code/check_boolean_ward_structure.py) evaluates all 128 seven-site spin configurations at \(e^\beta=2\), checks the conditional score normalization for every neighbor configuration, and computes the full Walsh expansions. Each component has ten degree-two, twenty degree-four, and two degree-six monomials. The protected coefficients are exactly

\[
\frac{C^2S^2}{2}=\frac{65025}{8192},\qquad
-\frac{S^4}{2}=-\frac{50625}{8192}.
\]

The script groups every support by its translation orbit and verifies that no other monomial contributes to the eight protected coordinates. It checks all 48 signed coordinate permutations on all three components. The retained rational report is [boolean-ward-structure-checks.json](../output/boolean-ward-structure-checks.json). These tests check the explicit formulas; the orbit proof above establishes the result for every \(\beta>0\).
