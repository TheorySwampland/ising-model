# Sharper information bounds for the unforced FK source

Unit: Ising 3.3.6. Author: endpoint-bridge contributor; the root contributor jointly developed the conditional edge-information statement in Section 7. This is new development after completion of the nonparticipant review of the original current–FK manuscript. The additional projection argument below was not used as a premise in that review and is submitted separately for nonparticipant review.

The proved input is current-fk-completion.md, canonical SHA-256 7e80d21e1cb076158774b3f9e53ec958c41a4996ec57fb82668508a5b0c8eec5. Its root-authored finite coupling, exact source normalization, actual critical component completion and fixed summable-source passage are retained. Its review SHA-256 is 8db585f5980d558452b09cb87a3e4a6ac4044bb3dcd4ee67d4eae4a963b87f64.

## 1. The original source and the observed record

Use the same finite free zero-field ferromagnet and nonzero nonnegative source \(w\). Let \(\sigma,\tau\) be two independent original Ising replicas, and set
\[
X=\sum_xw_x\sigma_x,\qquad
Y=\sum_xw_x\tau_x,\qquad
C=\mathbb EX^2,\qquad
\delta=\frac{3C^2-\mathbb EX^4}{2C^2}.
\tag{FI1}
\]
The source current experiment samples ordered marks with
\[
\pi(x,y)=\frac{w_xw_yG_J(x,y)}C
\]
and the original independent pair-source and vacuum integer currents, precisely as in (F2). Repeated marks remain included.

Let \(\widehat{\mathcal B}\) denote the extended base law retaining both original spins and their FK coins. Its spin marginal is the original product law. Put \(q=\sigma\tau\); conditional on \(q\), the base FK graph \(\Omega\) is the free cluster-weight-two model on \(H(q)\) at edge parameters \(1-e^{-4J_e}\). Let \(\mathcal B\) be the marginal of \((q,\Omega)\), and let
\[
\mathscr O=\sigma(q,\Omega)
\]
be the entire observed allocation/FK record.

For each complete FK component \(D\), write \(W_D=\sum_{x\in D}w_x\). The exact source-output identity (F7)–(F9) says that, after the original marks and the integer currents are hidden, the unforced output has density
\[
\rho(q,\Omega)=\frac1C\sum_DW_D^2
\tag{FI2}
\]
against \(\mathcal B\). This identity concerns the same original current law and its Bernoulli augmentation. It does not introduce another source prior or another integer vacuum current.

## 2. The additional conditional projection

Given \((q,\Omega)\) under \(\widehat{\mathcal B}\), the first-replica spin is a fair independent sign \(\varepsilon_D\) on each complete FK component. The allocation is constant there, with value \(q_D\), and the second-replica spin is \(q_D\varepsilon_D\). Consequently
\[
X=\sum_DW_D\varepsilon_D,\qquad
Y=\sum_Dq_DW_D\varepsilon_D
\]
under this conditional law, and
\[
\mathbb E_{\widehat{\mathcal B}}(X^2\mid\mathscr O)
=\mathbb E_{\widehat{\mathcal B}}(Y^2\mid\mathscr O)
=\sum_DW_D^2.
\]
Thus the same density is a projection of the average of the two squared fields:
\[
\boxed{
\rho
=\mathbb E_{\widehat{\mathcal B}}
\left[\frac{X^2+Y^2}{2C}\,\middle|\,\mathscr O\right].
}
\tag{FI3}
\]
The component-sign computation retains the relation \(\tau=q\sigma\). Replica independence is used in the unconditional moment calculations below.

The previous manuscript used the valid projection of \(X^2/C\) to obtain its full-FK bounds. Equation (FI3) supplies an additional projection with a smaller moment ceiling. This is a direct argument on the complete observed record; the smaller coloring-marginal bound is not simply transferred to a finer observation.

## 3. Second moment and relative entropy

Put \(Z=(X^2+Y^2)/(2C)\). Independence and identical distribution of the original replicas give
\[
\mathbb EZ=1,\qquad
\mathbb EZ^2
=\frac{2\mathbb EX^4+2C^2}{4C^2}
=2-\delta.
\]
Conditional Jensen applied to (FI3) proves
\[
\boxed{
\mathbb E_{\mathcal B}\rho^2\le2-\delta,\qquad
\chi^2(\rho\mathcal B\Vert\mathcal B)
=\operatorname{Var}_{\mathcal B}\rho\le1-\delta.
}
\tag{FI4}
\]
Using Jensen under the source law \(\rho\mathcal B\) also yields
\[
\boxed{
D(\rho\mathcal B\Vert\mathcal B)
\le\log\mathbb E_{\mathcal B}\rho^2
\le\log(2-\delta)\le\log2.
}
\tag{FI5}
\]
The original nonnegative-source fourth-moment inequality and \(\mathbb EX^4\ge C^2\) give \(0\le\delta\le1\), so all displayed bounds have the stated range.

These constants concern the unforced density \(\rho\). The marked component's sign-conditioned outputs have their own conditional moments, as specified in (F11)–(F13).

## 4. All moments and the exponential ceiling

For every integer \(j\ge0\), the original nonnegative-source Wick domination gives
\[
\mathbb EX^{2j}\le(2j-1)!!\,C^j,
\]
with \((-1)!!=1\). The identical bound holds for \(Y\). Expanding \(Z^k\) and using independence of the two replicas gives
\[
\begin{aligned}
\mathbb E_{\mathcal B}\rho^k
&\le\mathbb E_{\widehat{\mathcal B}}Z^k\\
&=\frac1{2^kC^k}\sum_{j=0}^k
{k\choose j}\mathbb EX^{2j}\mathbb EY^{2k-2j}\\
&\le 2^{-k}\sum_{j=0}^k
{k\choose j}(2j-1)!!(2k-2j-1)!!\\
&=k!.
\end{aligned}
\tag{FI6}
\]
The last finite numerical convolution is the coefficient identity obtained by squaring the power series for \((1-z)^{-1/2}\). It evaluates the numerical upper bounds; no Gaussian law is substituted for the physical fields.

Since \(\rho\ge0\), summing its nonnegative exponential series yields
\[
\boxed{
\mathbb E_{\mathcal B}e^{\lambda\rho}
\le\sum_{k=0}^\infty\lambda^k
=\frac1{1-\lambda},
\qquad 0\le\lambda<1.
}
\tag{FI7}
\]
Thus the complete unforced FK output has the factorial likelihood-moment ceiling. The equality of its moment ceiling with a coloring bound does not identify those two observed laws or their actual variances.

## 5. The improved original-current tail transfer

Let \(T\) be any fixed finite collection of roots and let \(E_{T,L}\) be the base FK event that one of their components leaves \(B_L\). The original augmentation contains every component of \(N=n_1+n_2\), and its unforced output density is still \(\rho\). The same calculation as (F17), now using (FI4), gives
\[
\boxed{
\mathcal Q_{w,\Lambda}
\bigl(\exists v\in T:C_v(N)\not\subseteq B_L\bigr)
\le
\sqrt{2-\delta_\Lambda}\,
\mathcal B_\Lambda(E_{T,L})^{1/2}.
}
\tag{FI8}
\]
It retains the original mark average before applying Cauchy–Schwarz. No fixed-pair reciprocal correlation or path factor is introduced.

In the actual critical law the corresponding statement is
\[
\boxed{
\mathcal Q_{w,c}
\bigl(\exists v\in T:C_v(N)\not\subseteq B_L\bigr)
\le
\sqrt{2-\delta_c}\,
\mathcal B_c(E_{T,L})^{1/2}.
}
\tag{FI9}
\]
For fixed finite-support source and fixed \(L\), the first-exit event is local and (FI9) follows from the already proved current and base-FK local convergence. It also follows directly from the actual infinite augmentation established in Sections 8–9 of the input. Its proof of completion used the earlier sufficient bound, so the present strengthening does not create a circular dependency.

The coefficient is at most \(\sqrt2\). The base critical FK tail still supplies the tail function; this note obtains no quantitative decay rate uniform in a growing source scale.

## 6. Fixed-source critical and summable passages

For completeness the projection (FI3) itself holds for the actual critical observed record, without postulating an infinite conditional FK law on the agreement graph.

Fix finitely supported \(w\), and let \(\Phi(q,\Omega)\) be a bounded cylinder observable. The joint spin/coin construction is local, \(Z_\Lambda\) is a bounded local spin function with convergent normalizer, and the input's Section 9 proves convergence of \(\rho_\Lambda\) against bounded local FK/allocation observables. Hence
\[
\begin{aligned}
\mathbb E_{\widehat{\mathcal B}_c}[Z_c\Phi]
&=\lim_{\Lambda\uparrow\mathbb Z^3}
\mathbb E_{\widehat{\mathcal B}_\Lambda}[Z_\Lambda\Phi]\\
&=\lim_{\Lambda\uparrow\mathbb Z^3}
\mathbb E_{\mathcal B_\Lambda}[\rho_\Lambda\Phi]\\
&=\mathbb E_{\mathcal B_c}[\rho_c\Phi].
\end{aligned}
\tag{FI10}
\]
Cylinder tests and the monotone-class theorem identify the full conditional expectation in (FI3). The latent critical spin marginal remains the product of two original critical free states. Consequently (FI4)–(FI7) hold there directly. Alternatively, their finite-source moments and entropies pass by the input's complete base FK root-cluster convergence and fixed-source boundedness.

Now let \(w\) be any fixed nonzero nonnegative \(\ell^1(\mathbb Z^3)\) source, including a full Gaussian profile at a fixed physical scale. Apply the input's (F21)–(F23) in the same critical background. For \(w^A=w\mathbf1_A\), choose \(A_0\subseteq A\) with \(c_0=\sum_{x\in A_0}w_x^2>0\). Then
\[
\|X_w-X_{w^A}\|_\infty,\ 
\|Y_w-Y_{w^A}\|_\infty
\le W-W_A,\qquad
C_A\ge c_0,\qquad C_A\to C.
\]
It follows that \(Z_{w^A}\to Z_w\) uniformly. The cluster-numerator bound (F23) gives uniform convergence \(\rho_{w^A}\to\rho_w\). Conditional expectation is a contraction in the uniform norm, so (FI3) passes to this full summable source.

The same bounds place all these fixed-source densities in a common finite interval. Therefore every fixed likelihood moment and the relative entropy pass, with the continuous convention \(u\log u=0\) at zero. The fourth spin moments pass by uniform convergence of the spin sums, preserving the original \(\delta\). The exponential ceiling follows again from the nonnegative moment series, and the tail bound follows from the actual augmented law with density \(\rho_w\mathcal B_c\).

All source outputs and complete current records in this passage are the original ones: (F22) identifies finite-source truncation as conditioning the original marks, and its uniform outer-box error permits their restoration. In (FI9), \(T\) remains finite. A random marked component for an infinitely supported profile is handled by first truncating the marks into a finite \(A\), applying the fixed-root statement there, and restoring the summable mark tail.

The order remains: finite-support outer-volume limit, restoration of the chosen fixed summable source, and only afterward variation of its physical scale.

## 7. Conditional information in the FK edges

The root contributor supplied the following additional chain-rule statement. It identifies how much of the full observed-output information can be contributed by the FK edges once the allocation is known.

By (F10), the base allocation law is \(\mu\), its source marginal is \(m\mu\), and \(m=\mathbb E_{\mathcal B}(\rho\mid q)\). Write \(\mathcal B^\rho=\rho\mathcal B\). In finite volume, and also for the actual critical laws above, their conditional edge distributions satisfy
\[
\frac{d\mathcal B^\rho(\,\cdot\mid q)}
{d\mathcal B(\,\cdot\mid q)}(\Omega)
=\frac{\rho(q,\Omega)}{m(q)}
\quad\text{for }m\mu\text{-almost every }q.
\]
The conditional distributions here are disintegrations of the actual joint laws. In infinite volume this notation does not assert a further free-state identification on the random agreement graph.

At a fixed nonnegative summable source,
\[
\frac{\sum_xw_x^2}{C}\le\rho\le\frac{W^2}{C},
\]
and the same bounds hold for \(m\). Thus the conditional ratio and the logarithms needed for the chain calculation are integrable. Splitting \(\log\rho=\log m+\log(\rho/m)\) gives
\[
\boxed{
D(\rho\mathcal B\Vert\mathcal B)
=D(m\mu\Vert\mu)
+\mathbb E_{m\mu}
D\bigl(\mathcal B^\rho(\,\cdot\mid q)
\Vert\mathcal B(\,\cdot\mid q)\bigr).
}
\tag{FI11}
\]
Combining this equality with (FI5) proves
\[
\boxed{
0\le
\mathbb E_{m\mu}
D\bigl(\mathcal B^\rho(\,\cdot\mid q)
\Vert\mathcal B(\,\cdot\mid q)\bigr)
\le\log(2-\delta)-D(m\mu\Vert\mu).
}
\tag{FI12}
\]
This is an information identity for the enlarged observed record. A nonnegative covariance or physical-deficit telescope along FK-edge queries would require its own argument.

## Scope and review

The input's qualitative current-component completion and summable-source conclusions remain credited to their stated predecessors and to the independent proof already reviewed. This note adds the two-replica squared-field projection for the full unforced FK output, its sharper information bounds, the improved coefficient in the original source-averaged tail transfer, and the conditional edge-information budget.

In particular \(\operatorname{Var}_{\mathcal B}\rho\le1-\delta\) is an absolute ceiling. It does not prove a bound proportional to \(\delta\) for the common allocation fluctuation, transfer geometric lower bounds backwards through the FK augmentation, or establish a positive macroscopic fourth-deficit amplitude. The non-Gaussian conformal-limit target remains open.

The [separate nonparticipant review](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/fk-source-information-sharpening-review.md) passed (FI1)–(FI12), independently reconstructing the complete observed-record projection, information constants, critical and summable-source passages, and conditional edge-information chain. The query-bridge reviewer did not participate in the endpoint contributor's strengthening or the root contributor's Section 7 development. No numerical experiment or repeated enumeration was used.
