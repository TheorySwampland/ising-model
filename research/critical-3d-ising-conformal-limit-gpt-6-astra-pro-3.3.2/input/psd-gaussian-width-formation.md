# Formation successor: a uniform same-coupling Gaussian width comparison

**Author-side formation note, 2026-10-12 UTC. This is not an independent review or an adoption vote. The frozen polarized-root manuscript is unchanged.**

The complete frozen manuscript `../polarized-root-loss-and-gaussian-width-bridge.md` was read. This note supplies a successor deduction from an additional actual-Ising input: positive semidefiniteness of the averaged fourth-cumulant kernel. The parent author supplied and directly checked that input against Ding–Song–Sun, arXiv:2107.09243v3, Corollary 1.3; the parent checkpoint is `../dss-averaged-fourpoint-kernel-successor.md`. This note does not claim a separate direct reading or independent audit of that primary theorem.

The new deduction below uses positive semidefiniteness, entrywise nonnegativity, and the exact triangle symmetry together. It proves the missing smaller-width-to-larger-width comparison with a uniform constant, at the same actual subcritical coupling. No spatial monotonicity of the connected four-point function is assumed.

## 1. Actual-Ising input and notation

Fix one coupling `0 < beta < beta_c` in the genuine infinite nearest-neighbor free Ising model on `Z^3`. Every quantity in this note remains at this beta. Let

\[
 Q_\beta(i,j)
 =\frac12\sum_y K_4(0,y,i,j)
 =-\frac12\sum_y U_4(0,y,i,j).
 \tag{GW1}
\]

The frozen manuscript's union identity and summability give

\[
 A_{\rm union}(R;\beta)
 =\sum_{i,j} w_R(i)w_R(j)Q_\beta(i,j),
 \qquad w_R(x)=e^{-|x|^2/(2R^2)}.
 \tag{GW2}
\]

The kernel is symmetric and entrywise nonnegative. Full four-slot symmetry, translation invariance, and the summation in `y` give the exact triangle transformation

\[
 Q_\beta(i,j)=Q_\beta(-i,j-i).
 \tag{GW3}
\]

For clarity, translate the quartet `(0,y,i,j)` by `-i`, permute its `0` occurrence back to the first slot, and reindex `y-i`. This proves GW3 without comparing any two different temperatures.

The additional input is that `Q_beta` is positive semidefinite on finitely supported real probes:

\[
 \sum_{i,j} f(i)f(j)Q_\beta(i,j)\ge0.
 \tag{GW4}
\]

Here is the deduction from the supplied Ding–Song–Sun input. On a finite free ferromagnetic graph, their covariance domination states that for every real field vector `g`,

\[
 \operatorname{Cov}_{g}(\sigma_a,\sigma_b)
 \le G_0(a,b).
\]

For an arbitrary signed, finitely supported probe `f`, set `g=tf`. The covariance is even and analytic in `t`, and has a maximum at zero. Its second derivative at zero is

\[
 \sum_{i,j}f(i)f(j)U_4(a,b,i,j)\le0.
\]

Thus each matrix `K_4(a,b; i,j)` is positive semidefinite. Pass to the infinite state at finitely many marked labels and then sum nonnegative quadratic forms in `y`. The latter sum is well defined: the frozen union formula gives

\[
 0\le \tfrac12 K_4(0,y,i,j)\le G(0,y)G(i,j),
\]

and `chi < infinity`. This proves GW4. This averaged-kernel assertion does not assert positive semidefiniteness of a deterministic hole difference `d_C`.

## 2. A finite-set difference lemma

The following algebraic lemma applies in any lattice dimension `d`. Let `Q` be a symmetric, entrywise nonnegative kernel, positive semidefinite on finitely supported real probes, and suppose

\[
 Q(i,j)=Q(-i,j-i).
\]

Write

\[
 B_Q(f,g)=\sum_{i,j} f(i)g(j)Q(i,j),
 \qquad E(S)=B_Q(\mathbf1_S,\mathbf1_S)
\]

for finite sets `S`. Then

\[
 \boxed{E(S)\le E(S-S).}
 \tag{GW5}
\]

**Proof.** Put `D=S-S`, so `D=-D`. Triangle transport and entrywise nonnegativity give

\[
 \begin{aligned}
 E(S)
 &=\sum_{i,j\in S}Q(-i,j-i)\\
 &\le\sum_{u\in-S}\sum_{v\in D}Q(u,v)
 =B_Q(\mathbf1_{-S},\mathbf1_D).
 \end{aligned}
\]

The change `(i,j) -> (-i,j-i)` is injective; its image is a subset of `(-S) x D`. Positive-semidefinite Cauchy–Schwarz therefore gives

\[
 E(S)^2\le E(-S)E(D).
\]

Apply the same reasoning to `-S`:

\[
 E(-S)^2\le E(S)E(D).
\]

If either of the first two energies is zero, the two inequalities imply both are zero. Otherwise combine them to obtain

\[
 E(S)^4\le E(-S)^2E(D)^2\le E(S)E(D)^3,
\]

and divide by `E(S)`. This gives GW5, and also `E(-S) <= E(D)`. No spatial inversion assumption is needed. QED.

In particular, every translate of one box has energy at most that of its centered difference box. This is a statement about integrated quadratic energies, not pointwise spatial monotonicity of `Q` or `U_4`.

## 3. Explicit Gaussian width comparison in every dimension

Let `R > 0`, `r > 0`, and put `alpha=R/r`. For the kernel in Section 2 define

\[
 A_Q(t)=\sum_{i,j}w_t(i)w_t(j)Q(i,j).
\]

Then

\[
 \boxed{
 A_Q(r)\ge c_d(\alpha)A_Q(R),
 \qquad
 c_d(\alpha)=e^{-d}\bigl(2+\alpha\sqrt{2\pi}\bigr)^{-2d}.
 }
 \tag{GW6}
\]

The constants are intentionally elementary and are not optimized. The proof covers all positive widths, including widths below the lattice spacing.

**Proof.** Let

\[
 \ell=\lfloor r\rfloor+1,\qquad
 B=\{0,1,\ldots,\ell-1\}^d,\qquad
 B_k=\ell k+B\quad(k\in\mathbb Z^d),
\]

so the `B_k` partition the lattice. Their common difference box is

\[
 D=B-B=\{-(\ell-1),\ldots,\ell-1\}^d.
\]

GW5 gives `E(B_k) <= E(D)` for every `k`. Positive-semidefinite Cauchy–Schwarz then gives, for all `k,l`,

\[
 0\le B_Q(\mathbf1_{B_k},\mathbf1_{B_l})\le E(D).
 \tag{GW7}
\]

Set

\[
 a_k=\sup_{x\in B_k}w_R(x).
\]

By entrywise nonnegativity and GW7,

\[
 A_Q(R)
 \le\sum_{k,l}a_ka_lB_Q(\mathbf1_{B_k},\mathbf1_{B_l})
 \le E(D)\left(\sum_k a_k\right)^2.
 \tag{GW8}
\]

The Gaussian and the boxes factor by coordinate. In one dimension, the nonnegative intervals have nearest distances `0, ell, 2ell, ...` from zero, and the negative intervals have nearest distances `1, ell+1, 2ell+1, ...`. Hence

\[
 \begin{aligned}
 \sum_{k\in\mathbb Z}
 \sup_{x\in\ell k+\{0,\ldots,\ell-1\}}
 e^{-x^2/(2R^2)}
 &\le 2+2\sum_{n\ge1}e^{-\ell^2n^2/(2R^2)}\\
 &\le2+\sqrt{2\pi}\,R/\ell\\
 &\le2+\sqrt{2\pi}\,\alpha.
 \end{aligned}
 \tag{GW9}
\]

The second inequality follows by bounding the decreasing Gaussian sum by its integral on `[0,infinity)`. The final inequality uses `ell > r`. Therefore

\[
 \sum_{k\in\mathbb Z^d}a_k
 \le\bigl(2+\sqrt{2\pi}\,\alpha\bigr)^d.
 \tag{GW10}
\]

For every `i,j` in `D`,

\[
 |i|^2+|j|^2\le2d(\ell-1)^2\le2dr^2,
\]

so `w_r(i)w_r(j) >= e^{-d}`. Entrywise nonnegativity gives

\[
 A_Q(r)\ge e^{-d}E(D).
 \tag{GW11}
\]

Combine GW8, GW10, and GW11 to prove GW6. All infinite sums are nonnegative; alternatively first truncate to finitely many boxes and then use monotone convergence. QED.

## 4. The same-beta Ising conclusion

Apply GW6 to the actual kernel GW1 in dimension three. For every fixed `0 < beta < beta_c`, every `R > 0`, and every `alpha >= 1`,

\[
 \boxed{
 A_{\rm union}(R/\alpha;\beta)
 \ge \frac{A_{\rm union}(R;\beta)}
 {e^3(2+\alpha\sqrt{2\pi})^6}.
 }
 \tag{GW12}
\]

This is uniform in beta and R. The two sides use the same actual coupling, the same susceptibility, and the same endpoint density `G_beta(0,y)/chi(beta)`. No correlation-length estimate, temperature relabeling, or limiting passage in beta is used.

For the golden ratio `phi=(1+sqrt(5))/2`, define

\[
 c_* = \frac1{e^3(2+\varphi\sqrt{2\pi})^6}
 \approx 1.00944629657424\times10^{-6}.
 \tag{GW13}
\]

The frozen theorem PR32 now gives, for `rho` equal to native or bare,

\[
 \boxed{
 A_\rho(R;\beta)
 \ge \frac{2c_*}{3} A_{\rm union}(R;\beta)
 +\frac13\mathscr R_\rho(R/\varphi;\beta).
 }
 \tag{GW14}
\]

Thus the original-root same-width first means are comparable by a universal positive constant:

\[
 \frac{2c_*}{3}A_{\rm union}(R;\beta)
 \le A_{\rm nat}(R;\beta)
 \le A_{\rm bare}(R;\beta)
 \le A_{\rm union}(R;\beta),
 \qquad
 \frac{2c_*}{3}\approx6.729641977161601\times10^{-7}.
 \tag{GW15}
\]

The retained remainder in GW14 is nonnegative. These constants are not claimed sharp, and GW14 does not prove the original coefficient `2/3` at equal widths.

## 5. Literal susceptibility and LNR rows

For the original probability row in PR14, divide GW14 by the same `chi(beta)`:

\[
 \overline\nu_\beta(\Delta_R(C_\rho))
 \ge\frac{2c_*}{3}
 \overline\nu_\beta(\Delta_R(C_{\rm union}))
 +\frac{\mathscr R_\rho(R/\varphi;\beta)}{3\chi(\beta)}.
 \tag{GW16}
\]

At LNR's actual pair `(R,s)`, set precisely

\[
 \beta=\beta_R(s),\qquad
 \nu_R^s(F)=\frac1{\lambda_R}\sum_yG_\beta(0,y)
 E_\beta^{0y,\varnothing}F,\qquad
 r_{\rho,R}=\Delta_R(C_\rho)/C_R.
\]

Then the same-width first-mean comparison is

\[
 \boxed{
 \nu_R^s(r_{\rho,R})
 \ge \frac{2c_*}{3}\nu_R^s(r_{{\rm union},R})
 +\frac{\mathscr R_\rho(R/\varphi;\beta_R(s))}
 {3\lambda_R C_R}.
 }
 \tag{GW17}
\]

The finite row retains its original total mass `D_R(s)=chi(beta_R(s))/lambda_R`; it has not been replaced by a probability measure. Every term uses the original `C_R`, `lambda_R`, and `beta_R(s)`. In particular there is no use of `beta_(R/phi)(s)` or of `C_(R/phi)`.

This closes the frozen manuscript's unpaid fixed-factor width ratio and consequently supplies a fixed-factor same-width native/bare-to-union first-mean bridge. It does not bound the inverse-loss row `nu_R^s(r_union,R^(-1/2))`, determine the small-loss distribution, establish the sharp `2/3` same-width coefficient, or close the original conformal scaling-limit problem.

## 6. Formation and source boundary

The finite-set difference lemma GW5 and its Gaussian box summation GW6 are the deductions made here. The finite tensor, current-law, complete-component, hole, and first-mean bridge results in the frozen manuscript remain credited at their original scope. The external averaged-kernel positivity input is the Ding–Song–Sun covariance theorem supplied and source-checked by the parent author. This note is an author-side successor, not an independent confirmation of that input or of the frozen manuscript.

All writes for this subtask are confined to `intake/polarized_loss_route/width_successor/`. There are no peer edits, commits, forum posts, or remote writes. The separate manuscript and later independent review or author acceptance remain unchanged.
