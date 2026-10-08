# Independent review of pressure and finite-response certificate

Reviewer: `real_response`. Date: 2026-10-09, Asia/Shanghai. This is a mathematical proof review of two new Ising 3.3.9 notes, not a repeated audit of inaccessible historical papers.

## Verdict and inspected version

No material mathematical error was found in the inspected pressure comparison, one-field criterion, pure-power sufficient condition, or finite real-field certificate. The finite-response note contained malformed inline mathematical opening delimiters; on the root's explicit instruction, the reviewer repaired exactly 49 missing backslashes and changed no mathematical text. The correction was checked by deleting all opening-delimiter backslashes from the before and after strings and asserting equality.

The byte snapshots reviewed before any further author amendment were:

| File | SHA-256 |
| --- | --- |
| `work/source-audit.md` | `1f38bdaa895a88c9fe679e860982ad8f4f493fb76a3cfe5bf903f41757b4b3cb` |
| `work/finite-response-certificate.md`, after the delimiter-only repair | `1a48165a6e54a8af2f4d8cdf9fe9f0c806a9a2cce03ca2f5dba0d381a48fd010` |

The inspected source-audit version contained a pure-power pressure criterion, rather than a separate regular-variation statement. A safe regular-variation extension was independently derived and sent to the source author; its precise assumptions and proof are recorded in Section 4 below. Later text should be checked against that statement rather than presumed covered by the earlier hash.

## 1. Pressure comparison in the fixed free state

The target-state proof is correct, with the following indispensable order and sign checks.

1. **DLR boundary error.** For a fixed finite set, the boundary energy has absolute value at most \(\beta_c|\partial_e\Lambda|\). Both the numerator and denominator in \(Z_\Lambda^\tau(h)/Z_\Lambda^\tau(0)\) acquire factors in \([e^{-\beta_c|\partial_e\Lambda|},e^{\beta_c|\partial_e\Lambda|}]\). Their ratio therefore requires exactly the stated two-sided error \(e^{\pm2\beta_c|\partial_e\Lambda|}\). This remains true with mixed exterior spins and is uniform in that exterior configuration. The source field is dimensionless, so no additional \(\beta_c\) belongs beside h.

2. **State before observation volume.** The conditional expectation is taken in the already defined infinite zero-field free state. Integrating the uniform bound over that state's boundary law is legitimate. For a fixed h, the boundary/volume ratio tends to zero along a van Hove exhaustion, identifying its log-mgf per volume with the pressure difference. No interchange with \(h\to0\) is used.

3. **FKG sign and count.** For \(h\ge0\), each block exponential is nonnegative and increasing. The product of any finite collection retains both properties, so FKG may be iterated. It gives the full-box expectation greater than or equal to the product of block expectations. With exactly \(n^3\) disjoint translates of a rectangular block B, the full box has \(n^3|B|\) sites; division by this quantity gives the required *upper* bound on the one-block log-mgf after passage to pressure. No geometric gap or omitted boundary layer occurs in this tiling. Spin flip handles negative h.

4. **Translation invariance.** The proof uses translation invariance of the prescribed infinite free state, not translation invariance of one particular finite free box. This distinction is respected. Critical Gibbs uniqueness is not required for the FKG tiling step once the translation-invariant free state is fixed.

Consequently the inspected statement

\[
\log E_{\mu_{\beta_c}^{\mathrm f}}e^{hS_B}\le |B|P(h)
\]

is approved as stated. It is a pressure domination theorem for the actual observation law, not an identification of that law with an isolated free block.

## 2. Positive smooth-source comparison and normalized field

For a finite vector \(\mathbf h\ge0\), differentiating its log-mgf is valid because every involved observable is bounded. The inequality

\[
E[\sigma_xe^{\sum_yh_y\sigma_y}]
\ge E\sigma_x\,E e^{\sum_yh_y\sigma_y}=0
\]

uses the original state's FKG property and spin-flip mean zero. It does not require a separate assumption about the tilted state's association. The spin \(\sigma_x\) is an increasing real function; FKG allows its negative values. Thus raising all nonnegative coordinates from \(tw_x/\sqrt V\) to \(tA\mathbf1_B(x)/\sqrt V\) is justified. Symmetry handles t below zero.

For \(w_{R,x}=f(x/R)\), one fixed nonzero nonnegative compact smooth f has uniformly bounded maximum and support in an integer rectangle with \(O_f(R^3)\) sites. This suffices for the source-envelope comparison; neither radiality nor a positive plateau is needed at this step. The hypothesized variance lower bound is a separate condition.

The normalization uses the *actual source variance*. Symmetry and \(E X^2=1\) give \(E e^{tX}=E\cosh(tX)\ge1+t^2/2\), validating the pressure lower scale in (7). For finite support, the Lee–Yang paired product has no Gaussian quadratic factor, and

\[
0\le t^2/2-\log E e^{tX}\le gt^4/24
\]

has the right constants: \(\sum q_j=1/2\), \(\sum q_j^2=g/12\), and \(u-\log(1+u)\le u^2/2\). The one-field criterion then gives \(g\ge24\varepsilon/t_*^4\) exactly. Its field \(t_*\) and deficit \(\varepsilon\) must remain independent of source scale; the text says so.

## 3. Pure-power pressure criterion

Under the inspected assumptions

\[
P(h)\le C|h|^p,\quad 1\le p<2,\qquad
|B_R|\left(A_R/\sqrt{V_R}\right)^p\le C_0,\qquad
A_R/\sqrt{V_R}\to0,
\]

the normalized log-mgf is at most \(CC_0|t|^p\) for each fixed t and sufficiently large R. Choosing

\[
t_*\ge\max\{2,(4CC_0)^{1/(2-p)}\}
\]

indeed gives an upper bound \(t_*^2/4\). The field eventually lies in the interval where the pressure hypothesis is valid. Hence \(g_R\ge6/t_*^2\). There is no simultaneous large-t, large-R limiting argument hidden in this step: t is chosen once, then R is taken large.

For \(V_R\ge vR^{2(3-\Delta)}\), bounded \(A_R\), and \(|B_R|=O(R^3)\), the required cancellation is

\[
p=\frac3{3-\Delta},\qquad
3-p(3-\Delta)=0.
\]

The range \(\Delta\in(1/2,1)\) gives \(p\in(6/5,3/2)\), as stated. No amplitude or slowly varying factor can be discarded if the pure-power hypotheses are weakened.

## 4. Independently checked regular-variation extension

The following extension is valid and was communicated to the source author. Let

\[
a_R=A_R/\sqrt{V_R}\to0,
\quad \sup_{R\text{ sufficiently large}}|B_R|P(a_R)\le C_0<\infty,
\]

where \(P(h)>0\) for small positive h and

\[
\frac{P(th)}{P(h)}\longrightarrow t^p
\quad(h\downarrow0)
\]

for every fixed \(t>0\), with \(p<2\). Thus P is regularly varying at zero with index p; positivity is part of the usable ratio assumption. For any fixed t, the ratio is eventually at most \(2t^p\), so

\[
|B_R|P(t a_R)\le2C_0t^p.
\]

Choose once

\[
t_*\ge\max\{2,(8C_0)^{1/(2-p)}\}.
\]

Then the one-field criterion gives \(g_R\ge6/t_*^2\) eventually. No Potter bound is needed, since only one fixed t is used after this choice. If the amplitude assumption is only a finite limsup, first choose any finite positive \(C_0\) strictly above that limsup. Mere existence of a regular-variation index without the bounded scaled-pressure amplitude does not prove non-Gaussianity.

This review approves that extension's derivation, not an unread original Newman theorem or an uninspected future wording.

## 5. Finite real-field certificate

The independently checked finite certificate has the correct variance direction:

\[
\frac{Vh}{1+Dh^2/(6V)}\le m(h)\le U(h)
\quad\Rightarrow\quad
\frac D{V^2}\ge\frac6{hU(h)}-\frac6{Vh^2}
\ge\frac6{hU(h)}-\frac6{vh^2},
\]

because \(0<v\le V\). The positivity of U for h above zero follows from a positive source coefficient and ferromagnetic monotonicity. Nonnegativity of D permits the final positive part.

The comparator U is finite and legitimate even when local domains vary with source site. After conditioning one such domain under the actual local tilt, all exterior source factors are constants in that conditional distribution. The actual exterior spin configuration is dominated by plus, retaining the original nearest-neighbor couplings. The fixed source, local domains, inner variance graph, and field are chosen before outer free-volume exhaustion.

A nonnegative source and interaction weakening in a finite inner free graph give a genuine variance lower bound by GKS. This argument concerns the covariance contraction, not monotonicity of a fourth cumulant. The word “finite” is consequently justified: the right side uses partition-function ratios in finitely many explicit domains and a finite variance lower bound. A numerical implementation must still provide rigorous intervals for the critical coupling and source coefficients; the note explicitly keeps that obligation.

For the affine envelope \(U(h)\le B+Ch\), the coarse optimized expression uses

\[
F_C(s)=\frac{(s-C)^3}{s^2},\qquad
F_C'(s)=\frac{(s-C)^2(s+2C)}{s^3}>0\quad(s>C).
\]

This is exactly the monotonicity needed to replace V by v *after normalization*. The stronger H-bound also has the right direction: \(V\ge v\) implies \(C/V\le C/v\), hence \(H(C/V)\ge H(C/v)\), and the additional prefactor V improves. The cutoff coefficient \(1/8\) follows from \(H(1/2)\ge1/(4\sqrt3)\). The uniform criterion \(C_N\le\theta v_N\), \(B_N^2\le A_*v_N\) therefore yields \(K_N\ge6H(\theta)^2/A_*\).

No hidden infinite-volume variance remains in this certificate's inputs. There is still no verified family satisfying those uniform inequalities in the critical lattice.

## 6. Scope warning sent to the root

The intrinsic-radius sufficient boundary condition in the separate main response note should not be presented as the most plausible matching amplitude estimate. Under *hypothetical* matching powers \(\chi_N\asymp N^{3-2\Delta}\) and \(b_R\asymp R^{-\Delta}\), its radius \(R_N\asymp\sqrt{\chi_N}\) gives

\[
\left(\frac{W_Nb_{R_N}}{\sqrt{V_N}}\right)^2
\asymp N^{\Delta(2\Delta-1)}.
\]

For \(\Delta>1/2\), this diverges. Thus the intrinsic radius is useful for unconditional amplification, while an expected matching positive amplitude would naturally involve radii comparable to N and an independently controlled local susceptibility fraction. This power count does not invalidate any proved inequality and is not a theorem about the actual critical exponent. It was reported before publication so that a merely sufficient but probably too-strong rate would not be mistaken for a predicted one.

The review does not certify the historical source-access claims, the separate numerical checker, the root's subsequent scale-density argument, or the original full continuum conjecture. Those require their own explicit scope.
