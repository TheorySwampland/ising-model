# Cell Gaussianization has no universal fourth-defect direction

Unit: **Ising 3.3.8**, batch 02. Date: 2026-10-08 UTC.

**Status.** This is an exact finite ferromagnetic counterexample to a method-level monotonicity claim. It is **not** a counterexample to the critical cubic Ising problem, since the example has unequal couplings on a three-vertex graph. It shows that conditional Gaussianization, even with a nonnegative source and the exact same-law variance, can either raise or lower the normalized fourth moment. Therefore the cell replacement theorem's absolute error cannot be upgraded to a one-sided non-Gaussian defect transfer using only the general ferromagnetic inputs it employs.

## 1. The exact finite law and the observed record

Let `A,S,B` be spins in `{-1,1}` on a two-edge star with center `S`, zero external field, and positive couplings satisfying

\[
 \tanh J_{AS}=\frac12,\qquad
 \tanh J_{BS}=\frac45.
 \tag{CO1}
\]

Their joint law is proportional to

\[
 \left(1+\tfrac12 AS\right)
 \left(1+\tfrac45 BS\right).
 \tag{CO2}
\]

Reveal `A,B` and replace the conditional residual of the one-site interior `S` by a centered Gaussian with its **actual** conditional variance. For the nonnegative source

\[
 M_w=wA+S,\qquad w\ge0,
 \tag{CO3}
\]

write

\[
 m=\mathbb E[S\mid A,B],\quad v=1-m^2,\quad
 P=wA+m,\quad Y_w=P+\sqrt v\,Z,
 \qquad Z\sim N(0,1),
 \tag{CO4}
\]

with `Z` independent of the spins. This is precisely a predictor-plus-conditional-Gaussian construction for one cell. Conditional means and variances, and hence the unconditional variance, are identical.

The observed law and conditional mean are

\[
 \mathbb P(A=a,B=b)=\frac14\left(1+\frac25ab\right),
 \qquad
 m(a,b)=\frac{\frac12a+\frac45b}{1+\frac25ab}.
 \tag{CO5}
\]

Consequently, with total probability `7/10`, `A=B` and `m=(13/14)A`; with total probability `3/10`, `A=-B` and `m=-A/2`. All these quantities are exact rational numbers.

## 2. Exact fourth-moment difference

For a spin with conditional mean `m`, the centered third and fourth cumulants are

\[
 \kappa_3(S-m\mid A,B)=-2m(1-m^2),
 \qquad
 \kappa_4(S-m\mid A,B)=-2(1-m^2)(1-3m^2).
 \tag{CO6}
\]

The Gaussian replacement has the same first two conditional moments, zero third cumulant, and zero fourth cumulant. Expanding about the conditional predictor `P` gives

\[
 \begin{aligned}
 \mathbb E[Y_w^4-M_w^4\mid A,B]
 &=-4P\kappa_3(S-m\mid A,B)
   -\kappa_4(S-m\mid A,B)\\
 &=8wA m(1-m^2)+2(1-m^4).
 \end{aligned}
 \tag{CO7}
\]

From the two cases in (CO5),

\[
 \mathbb E[A m(1-m^2)]=-rac9{392},\qquad
 2\mathbb E(1-m^4)=\frac{2529}{2744}.
 \tag{CO8}
\]

Thus

\[
 \boxed{
 \mathbb EY_w^4-\mathbb EM_w^4
 =\frac{2529}{2744}-\frac9{49}w.}
 \tag{CO9}
\]

Both signs occur in the **same** finite ferromagnetic law with positive source coefficients:

| Source coefficient | Exact fourth-moment change |
| --- | --- |
| `w=1` | `+2025/2744` |
| `w=6` | `-495/2744` |

The exact common variance is

\[
 V_w=\mathbb EM_w^2=\mathbb EY_w^2=w^2+w+1,
 \tag{CO10}
\]

because `E(AS)=1/2`. In particular `V_6=43` and `E M_6^4=1957`. Dividing both fields by the same `sqrt(V_w)` preserves the sign in (CO9); the normalized fourth-cumulant change is exactly the right side divided by `V_w^2`.

## 3. Consequence for the research route

The example does not challenge the proved absolute `C_b^3` and fixed-moment error in [`cell-gaussianization.md`](cell-gaussianization.md). It explains why the conditional third cumulant cannot simply be ignored even when the full state and the full source law are spin-flip symmetric. The term `P kappa_3` in (CO7) is globally even and can contribute with either sign after conditioning and averaging.

Neither the Ising fourth inequality for the original positive source nor the fact that the residual is replaced by a Gaussian makes the resulting fourth defect monotone. An additional original-model mechanism would be needed for a one-sided non-Gaussian transfer. No such mechanism is asserted by this finite example.

## 4. Verification

The complete eight-state spin law and all four conditional records are enumerated independently in `check/check_cell_fourth_obstruction.py`, using exact fractions. The script checks (CO5)--(CO10) and both signs. These finite checks verify the algebra and the conditioning convention; they make no statement about `beta_c`, large cells, or a scaling limit.
