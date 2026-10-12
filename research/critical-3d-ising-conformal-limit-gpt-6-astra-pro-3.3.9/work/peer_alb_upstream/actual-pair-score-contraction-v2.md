# Actual pair-output curvature and a Gram-preserving score contraction

Ising 3.3.5 continuation, 2026-10-12 UTC. Sole mathematical author: `/root/advance_actual_average`. Root proposed investigating the actual strongly log-concave output and required the original pair normalizer to remain visible; root also emphasized that the spectral estimate in Section 5 must be made only after the common-output component sum. Those contributions are author-side guidance, not an independent review. This scratch candidate requires a complete nonauthor review before adoption. No repository file or other research unit has been edited.

## 1. What is proved, and what remains open

At small positive time, the **exact actual-output law weighted by a fixed original current-component pair** is strongly log concave. More precisely, its log-Hessian has an entrywise majorant involving the original covariance operator. A finite-dimensional Langevin argument then controls covariances of the two actual deletion scores.

Summing this covariance estimate under the **unchanged original component probabilities and one shared actual output** gives a dimension-independent contraction for a matrix-contracted score. Equivalently, it bounds the divergence of the likelihood-weighted initial deletion tensor by its own original Gram likelihood energy. No bound on an individual pair normalizer is used. Its full gradient has only the explicit trace bound in Section 6; the trace can grow with the observation set.

This proves neither a uniform upper bound on the original Gram likelihood mass nor the required actual fourth-tensor estimate

\[
E\|\kappa_{4,h(t)}(X,s,s,s)\|_{\rm HS}^{2}\le C_tT_0.
\tag{AC0}
\]

The moving deletion Hessian is not replaced by its initial value. The source, rates, variance, and initial tensor normalizer are unchanged. The original non-Gaussian conformal scaling-limit goal remains **OPEN**.

## 2. Original model, current pair, and the exact positive density

Let \(\mu\) be a zero-field Ising law on a finite loopless graph with finite pair couplings \(J_e\ge0\). Keep the full source and rates

\[
X=\sum_xw_x\sigma_x,\quad w_x\ge0,\qquad
G_{ij}=E_0\sigma_i\sigma_j,\quad F=Gw,\quad
q_i\ge0,\quad q_iF_i\le w_i.
\]

Let \(I=\{i:q_i>0\}\), \(s_i=\sqrt{q_i}\sigma_i\),
\(A=\operatorname{Cov}_0(s)\) on \(I\), and suppose
\(\rho=\|A\|_{\rm op}\le1\). The new estimates below use this operator bound directly. Observation coordinates in source-free components need not be removed from the experiment. All matrices use the full finite \(I\); roots with \(f_k=E_0Xs_k=0\) contribute zero and are omitted only from the root sum.

Use the original source-plus-vacuum **complete union root-component law** \(Q_k\) of RP. The physical marked root is retained when the source and root coincide. In the notation of RP,

\[
Q_k(C)=\frac{\sum_xw_xW_{xk}(C)}{F_k}
       \left[\frac{Z_{\Lambda\setminus C}(0)}{Z_\Lambda(0)}\right]^2.
\]

Here \(W_{xk}(C)\) sums the original two currents on the induced graph \(C\), with sources \((\{x\}\triangle\{k\},\varnothing)\), complete union connected on \(C\), and both marked endpoints retained. No new component law is introduced by this definition.

It is convenient to use the unscaled actual observation coordinate

\[
z=O_t=t s+B_t,\qquad h_i=\sqrt{q_i}z_i,
\]

where \(B_t\) is independent Brownian noise. Define the normalized finite moment generating functions

\[
\zeta_U(z)=E_{\mu_U}
 \exp\!\left(\sum_{i\in I\cap U}z_i\sqrt{q_i}\sigma_i\right),
\qquad
R_C(z)=\frac{\zeta_{\Lambda\setminus C}(z)}{\zeta_\Lambda(z)}.
\tag{AC1}
\]

Every complement spin, mean and covariance is extended by zero on \(C\). Put

\[
\begin{split}
m(z)&=E_hs,&\quad m_C(z)&=\widetilde E_{\Lambda\setminus C,h}s,\\
C(z)&=\operatorname{Cov}_h(s),& C_C(z)&=\widetilde{\operatorname{Cov}}_{\Lambda\setminus C,h}(s),\\
d_C(z)&=m(z)-m_C(z),& B_{C,h}(z)&=C(z)-C_C(z),\\
B_C&=A-C_C(0),& M_C&=\sum_{i\in C\cap I}q_i.
\end{split}
\tag{AC2}
\]

In particular \(\nabla_z\log R_C=-d_C\) and
\(\nabla_zd_C=B_{C,h}\). The initial \(B_C\) is symmetric and entrywise nonnegative. A positive-semidefinite deletion order is not assumed for \(B_C\) or \(B_{C,h}\).

Write \(q_\Sigma=\sum_{i\in I}q_i\) and let \(\varphi_t\) be the centered Gaussian density with covariance \(tI\) on the same \(\mathbb R^I\). The actual density and the deleted zero-signal density are exactly

\[
p_t(z)=\varphi_t(z)e^{-tq_\Sigma/2}\zeta_\Lambda(z),
\quad
p^0_{C,t}(z)=\varphi_t(z)e^{-t(q_\Sigma-M_C)/2}
                         \zeta_{\Lambda\setminus C}(z).
\tag{AC3}
\]

Thus, with \(S_{C,D}=R_C^2R_D^2\),

\[
\begin{split}
\mathfrak Z_{C,D}(t)
&:=E_{P_t}S_{C,D}>0,\\
\nu_{C,D,t}(dz)
&:=\frac{p_t(z)S_{C,D}(z)}{\mathfrak Z_{C,D}(t)}\,dz,\\
p_tS_{C,D}
&=\varphi_t e^{-tq_\Sigma/2}
  \frac{\zeta_{\Lambda\setminus C}^{,2}
        \zeta_{\Lambda\setminus D}^{,2}}
       {\zeta_\Lambda^{,3}}\\
&=e^{-t(M_C+M_D)}\frac{(p^0_{C,t})^2(p^0_{D,t})^2}{p_t^3}.
\end{split}
\tag{AC4}
\]

The original third inverse power and all exterior partition functions remain in AC4. The measure \(\nu_{C,D,t}\) is an auxiliary positive normalized output measure for the fixed pair. It is not substituted for the actual experiment, and its normalizer \(\mathfrak Z_{C,D}\) is never asserted to be one or uniformly bounded. Finiteness follows from finite spin sums and Gaussian tails.

For the original ordered-observer tensor, including every repeated physical label, RP gives

\[
a_{kij}=-\kappa_{4,0}(X,s_k,s_i,s_j)=2f_kE_{Q_k}(B_C)_{ij},
\quad T_0=\sum_{kij}a_{kij}^2,
\]

\[
g_k(C,D)=\langle B_C,B_D\rangle_{\rm HS},\qquad
\Pi_0(k,C,D)=\frac{4f_k^2}{T_0}Q_k(C)Q_k(D)g_k(C,D).
\tag{AC5}
\]

On an active root, \(g_k(C,D)\ge q_k^2>0\), and \(T_0>0\). If there is no active root, the source tensor is identically zero and no normalized ratio is formed. The original likelihood-only Gram mass is

\[
\mathcal L(t):=E_{\Pi_0}\mathfrak Z_{C,D}(t)
 =\frac4{T_0}\sum_k f_k^2E_{P_t}\|U_k(z)\|_{\rm HS}^2,
\quad U_k(z):=E_{Q_k}[R_C(z)^2B_C].
\tag{AC6}
\]

The equality follows by expanding the original mean inside the square. It makes no independence claim about two output samples.

## 3. Curvature of the exact pair-output law

Ding–Song–Sun Corollary 1.3, FKG nonnegativity, and the zero-field domain comparison imply, entry by entry at every real field,

\[
0\le C(z)\le A,\qquad 0\le C_C(z),C_D(z)\le A.
\tag{AC7}
\]

Each matrix is separately positive semidefinite. Testing a signed vector through its absolute value gives

\[
0\preceq C(z),C_C(z),C_D(z)\preceq\rho I.
\tag{AC8}
\]

This does not assert \(C(z)\preceq A\), or any order between the full and deleted posterior covariances. AC7 also gives the useful entrywise bound

\[
|\nabla d_C(z)|=|B_{C,h}(z)|\le A.
\tag{AC9}
\]

Here absolute value is entrywise: the difference of two numbers in \([0,A_{ij}]\) has absolute value at most \(A_{ij}\).

Let \(V_{C,D,t}=-\log(d\nu_{C,D,t}/dz)\), up to an additive constant. AC4 gives exactly

\[
\nabla^2V_{C,D,t}(z)
 =t^{-1}I+3C(z)-2C_C(z)-2C_D(z).
\tag{AC10}
\]

Consequently

\[
(t^{-1}-4\rho)I\preceq\nabla^2V_{C,D,t}
\preceq(t^{-1}+3\rho)I,
\qquad
\left|\nabla^2V_{C,D,t}-t^{-1}I\right|\le4A
\quad\text{entrywise}.
\tag{AC11}
\]

The coefficient four in the entrywise estimate follows because
\(3C_{ij}-2(C_C)_{ij}-2(C_D)_{ij}\in[-4A_{ij},3A_{ij}]\); adding absolute values of all three terms would unnecessarily give seven.

For \(0<t\rho<1/4\), the law is strongly log concave. Its Poincare constant is at most \(t/(1-4t\rho)\). Every \(\zeta_U\), hence \(p_tS_{C,D}\), is invariant under the simultaneous map \(z\mapsto-z\). Therefore

\[
E_{\nu_{C,D,t}}z=0,\qquad E_{\nu_{C,D,t}}d_C
=E_{\nu_{C,D,t}}d_D=0,
\quad
\operatorname{Cov}_{\nu_{C,D,t}}(z)
\preceq\frac{t}{1-4t\rho}I.
\tag{AC12}
\]

The symmetry is global spin-flip symmetry; coordinatewise reflection symmetry is neither asserted nor needed. All statements in AC11–AC12 concern the normalized law. Multiplying an expectation back into the actual original pair average always restores \(\mathfrak Z_{C,D}\).

## 4. An entrywise covariance resolvent for the actual deletion scores

The operator Poincare inequality alone loses useful matrix structure. The entrywise part of AC11 gives a stronger covariance estimate.

**Finite covariance lemma.** Suppose an even smooth probability density on \(\mathbb R^n\) is proportional to \(e^{-V}\), and

\[
|\nabla^2V-t^{-1}I|\le4A\quad\text{entrywise},
\qquad 0<t\rho<1/4,
\]

where \(A\) is the original symmetric nonnegative covariance matrix. If smooth scalar functions \(f,g\) have deterministic entrywise gradient bounds \(|\nabla f|\le u\), \(|\nabla g|\le v\), with \(u,v\ge0\), then

\[
|\operatorname{Cov}_\nu(f,g)|
\le t\,u^T(I-4tA)^{-1}v.
\tag{AC13}
\]

Only the functions' covariance, rather than their uncentered product, is bounded in this general statement.

Here is a direct proof. Use the reversible Langevin diffusion with generator
\(\mathscr G=\Delta-\nabla V\cdot\nabla\), noise coefficient \(\sqrt2\), and semigroup \(P_u^\nu\). Its drift is globally Lipschitz in the present finite-spin application. The positive curvature in AC11 gives contraction and convergence to its invariant density. The Jacobian \(J_u\) of its solution with respect to its starting point satisfies

\[
J'_u=-\nabla^2V(Z_u)J_u,\qquad J_0=I.
\]

Writing \(\nabla^2V=t^{-1}I+E_u\), its variation-of-constants equation and \(|E_u|\le4A\) imply

\[
|J_u|\le e^{-u/t}I+
 \int_0^u e^{-(u-v)/t}\,4A|J_v|\,dv
\le\exp[-u(t^{-1}I-4A)]
\quad\text{entrywise}.
\tag{AC14}
\]

The last inequality follows by iterating the nonnegative integral inequality, or finite-dimensional positive comparison. No commutation of the actual random Hessians is used. The deterministic majorant is entrywise nonnegative.

Differentiating the semigroup under this flow gives
\(|\nabla P_u^\nu g|\le\exp[-u(t^{-1}I-4A)]v\). Integration by parts and convergence to equilibrium give

\[
\operatorname{Cov}_\nu(f,g)
=\int_0^\infty E_\nu
    [\nabla f\cdot\nabla P_u^\nu g],du.
\]

Applying the deterministic gradient bounds and integrating the matrix exponential proves AC13. All inverses and integrals are legitimate because \(t^{-1}I-4A\) is positive definite. Bounded smooth functions suffice here. The coordinate functions follow by truncation; their Gaussian moments and bounded gradients justify the limit. This proof also supplies the scalar Poincare bound stated above, using the corresponding Euclidean Jacobian bound.

Apply AC13 to \(f=(d_C)_i\), \(g=(d_D)_j\). Their gradient bounds are the \(i\)-th and \(j\)-th rows of \(A\), by AC9. Their means vanish by AC12. Defining

\[
H_t:=A^2(I-4tA)^{-1},\qquad
\eta_t:=\|H_t\|_{\rm op}=\frac{\rho^2}{1-4t\rho},
\]

we obtain the concrete actual-score covariance bound

\[
\boxed{
\left|E_{\nu_{C,D,t}}[(d_C)_i(d_D)_j]\right|
\le t(H_t)_{ij}.
}
\tag{AC15}
\]

The same bound holds if either score is replaced by the score of any other fixed deleted set, since that score is also odd and satisfies AC9. Both \(H_t\) and \((I-4tA)^{-1}\) are symmetric, positive semidefinite and entrywise nonnegative. The displayed value of \(\eta_t\) follows from the spectral decomposition of \(A\) and monotonicity of \(\lambda^2/(1-4t\lambda)\) for \(0\le\lambda\le\rho\).

## 5. A contraction that preserves the original Gram average

Define the vector with one initial-matrix contraction of the actual score,

\[
v_k(z):=E_{Q_k}[R_C(z)^2B_Cd_C(z)].
\tag{AC16}
\]

Then the following estimate holds on every finite graph in the stated class:

\[
\boxed{
\frac4{T_0}\sum_k f_k^2E_{P_t}\|v_k(z)\|_2^2
\le\frac{t\rho^2}{1-4t\rho}\,\mathcal L(t),
\qquad 0<t\rho<\frac14.
}
\tag{AC17}
\]

To prove it, fix the root and expand before estimating:

\[
\begin{split}
E_{P_t}\|v_k\|^2
&=\sum_{C,D}Q_k(C)Q_k(D)\mathfrak Z_{C,D}
 E_{\nu_{C,D,t}}[d_C^TB_CB_Dd_D]\\
&\le t\sum_{C,D}Q_k(C)Q_k(D)\mathfrak Z_{C,D}
       \operatorname{tr}(B_CB_DH_t)\\
&=tE_{P_t}\operatorname{tr}[U_k(z)^2H_t]\\
&\le t\eta_t E_{P_t}\|U_k(z)\|_{\rm HS}^2.
\end{split}
\tag{AC18}
\]

For the first inequality, every entry of \(B_CB_D\) is nonnegative, so AC15 bounds the cross expectation entry by entry. The third line restores \(\mathfrak Z_{C,D}=E_{P_t}R_C^2R_D^2\) and performs **both original component sums under their one common output**. Only then is a spectral bound used: \(U_k\) is symmetric, hence \(U_k^2\succeq0\), so \(\operatorname{tr}(U_k^2H_t)\le\eta_t\operatorname{tr}(U_k^2)\).

In particular, no pairwise estimate
\(\operatorname{tr}(B_CB_DH_t)\le\eta_t\langle B_C,B_D\rangle\)
is used or claimed. Such a step would be unjustified for these possibly indefinite deletion matrices. No Jensen replacement of \(\|E_{Q_k}(\cdot)\|^2\) by a component second moment occurs. Multiplying AC18 by the original \(4f_k^2/T_0\) and summing proves AC17.

The same proof works with any fixed entrywise nonnegative matrix marks \(M_C\) of common size in place of \(B_C\), with \(U=E_QR_C^2M_C\) and \(v=E_QR_C^2M_Cd_C\); the summed matrix is then \(U^TU\), which is positive semidefinite. Symmetry of the marks is needed only to identify the original \(U_k^2\) expression in AC18.

For a tensor interpretation, put

\[
\mathfrak A_{kij}(z):=2f_k(U_k(z))_{ij},
\qquad
(\operatorname{div}\mathfrak A)_{ki}
:=\sum_j\partial_{z_j}\mathfrak A_{kij}.
\]

Since the matrix mark is fixed,
\(\operatorname{div}\mathfrak A=-4f_kv_k\) on each root. Therefore

\[
\boxed{
E_{P_t}\|\operatorname{div}\mathfrak A\|_{\rm HS}^2
\le\frac{4t\rho^2}{1-4t\rho}
 E_{P_t}\|\mathfrak A\|_{\rm HS}^2
=\frac{4t\rho^2}{1-4t\rho}T_0\mathcal L(t).
}
\tag{AC19}
\]

This is a finite positive-time bound for an actual contracted score, with no observation-count factor. Its right side is the original Gram likelihood energy, not a componentwise or auxiliary annealed normalizer. On a finite forest, the already proved GL19 supplies \(\mathcal L(t)\le1\), so AC17–AC19 have the corresponding original-\(T_0\) bounds. The forest specialization is a consequence of the old likelihood theorem; the complete posterior fourth-tensor bound on trees was already known and is not claimed here as new.

## 6. The full-gradient fee and the exact boundary of this payment

The full gradient of \(U_k\) is

\[
\partial_{z_\ell}(U_k)_{ij}
=-2E_{Q_k}[R_C^2(B_C)_{ij}(d_C)_\ell].
\]

Its squared norm contracts the pair through
\(g_k(C,D)d_C\cdot d_D\), rather than through
\(d_C^TB_CB_Dd_D\). The same covariance lemma gives the valid bound

\[
\boxed{
E_{P_t}\|\nabla\mathfrak A\|_{\rm HS}^2
\le4t\,\Xi_t\,E_{P_t}\|\mathfrak A\|_{\rm HS}^2,
\qquad
\Xi_t:=\operatorname{tr}[A^2(I-4tA)^{-1}].
}
\tag{AC20}
\]

Indeed, after the same expansion and exact restoration of each normalizer,
\(E_\nu d_C\cdot d_D\le t\operatorname{tr}H_t\); the remaining positive coefficient is precisely the original Gram coefficient. This is the uncontracted score square appearing in GL11. The quantity \(\Xi_t\) is not bounded independently of the observation set by \(\rho\le1\): for \(n\) independent spins with \(w_i=q_i=1\), \(A=I_n\) and \(\Xi_t=n/(1-4t)\). This example diagnoses the loss in AC20; it is not a counterexample to AC0, or to a sharper full-gradient inequality.

For the target, the current identity uses

\[
H_C(z)=B_{C,h}(z)-2d_C(z)d_C(z)^T,
\]

\[
-\kappa_{4,h}(X,s_k,s_i,s_j)
=2f_kE_{Q_k}[R_C^2(H_C)_{ij}],
\]

\[
\frac{E\|\kappa_{4,h}(X,s,s,s)\|_{\rm HS}^2}{T_0}
=E_{\Pi_0}\left[
\frac{\mathfrak Z_{C,D}(t)}{g_k(C,D)}
 E_{\nu_{C,D,t}}\langle H_C,H_D\rangle_{\rm HS}
\right].
\tag{AC21}
\]

Although \(\mathfrak A(0)=a\), the tensor \(\mathfrak A(z)\) in AC19 is not the moving tensor in AC21. The present proof controls one contraction of its actual score; it does not control the full gradient without \(\Xi_t\), its likelihood mass \(\mathcal L(t)\) on cyclic graphs, or the signed moving \(H_C,H_D\) in AC21. The already paid DC initial fees \(14/28/36\) contain neither \(\mathfrak Z_{C,D}(t)\) nor the trace factor in AC20, so they cannot be inserted to remove either cost without an additional argument.

The concrete unpaid continuation exposed here is to retain the common-output sum while controlling the **uncontracted score trace** in AC20, or to exploit its cancellation against the mass term in GL11. Paying the contracted score AC17 is insufficient for that step. Even such a likelihood improvement would still need the stated moving-Hessian comparison in AC21. The auxiliary ferromagnetic multilayer transport MT6 and its exact exterior ratio MT21 do not identify either of these actual output costs.

## 7. An exact actual-output Bochner interface of lower derivative order

For completeness, there is also an exact whole-source interface which keeps the actual normalizer and replaces the squared Hessian by a scalar generator residual. This interface is not used in AC17–AC20 and does not supply its own relative upper estimate.

Let \(r_k(z)=\operatorname{Cov}_h(X,s_k)\), so \(r_k=f_kE_{Q_k}R_C^2\), and let \(\mu_X(z)=E_hX\). Both \(\zeta_\Lambda\) and \(E_0[Xe^{z\cdot s}]\) satisfy \(\Delta f=q_\Sigma f\), since \(\sum_i s_i^2=q_\Sigma\) pointwise. Taking their quotient and then one field derivative gives

\[
\tfrac12\Delta\mu_X+m\cdot\nabla\mu_X=0,
\qquad
\tfrac12\Delta r_k+m\cdot\nabla r_k=-(Cr)_k.
\tag{AC22}
\]

For the actual output density let

\[
\mathscr D_t=\Delta+(m-z/t)\cdot\nabla,
\quad
K_t^{\rm out}=t^{-1}I-C(z),
\quad
\mathscr S_{k,t}=2(Cr)_k+(m+z/t)\cdot\nabla r_k.
\]

Thus \(\mathscr D_t r_k=-\mathscr S_{k,t}\). Integration by parts for the actual density gives the polarized Bochner identity; after summing roots it reads

\[
\boxed{
E_{P_t}\|\kappa_{4,h}(X,s,s,s)\|_{\rm HS}^2
+\sum_kE_{P_t}[(\nabla r_k)^TK_t^{\rm out}\nabla r_k]
=\sum_kE_{P_t}|\mathscr S_{k,t}|^2.
}
\tag{AC23}
\]

One direct verification starts from
\(\tfrac12\mathscr D_t|\nabla f|^2
=\nabla f\cdot\nabla\mathscr D_tf
+\|\nabla^2f\|_{\rm HS}^2
+\nabla f^TK_t^{\rm out}\nabla f\),
integrates, and uses self-adjointness to replace
\(-E\nabla f\cdot\nabla\mathscr D_tf\) by
\(E(\mathscr D_tf)^2\). Finite-spin bounded derivatives and Gaussian tails justify cutoffs and all integrations. The Hessian \(\nabla^2r_k\) is the actual fourth cumulant, with every repeated occurrence retained.

For \(t\rho<1\), \(K_t^{\rm out}\succeq(t^{-1}-\rho)I\), so AC23 supplies a favorable nonnegative term. A relative bound on the explicit first-derivative residual \(\sum_kE|\mathscr S_{k,t}|^2\) would therefore suffice for AC0. The two pieces of \(\mathscr S\) must stay together: separately bounding \(2Cr\) and \((m+z/t)\cdot\nabla r\) can introduce the squared trace of the initial Hessian and lose the original Hilbert–Schmidt normalization. No such residual bound is proved here. This is an exact finite-time alternative interface, rather than a zero-time Taylor argument or a replacement observation law.

## 8. Source ledger and review boundary

- Root `AGENTS.md` was read completely. `AGENTS2.md` was not read. Only the assigned scratch directory was written.
- RP `work/root-pair-posterior-budget.md`: read completely, including the original law, actual joint density, Gram normalization, repeated-root channel, current Hessian formula, and the counterexample to Jensen payment. Its NW/NL current-decomposition ancestors were not newly read or re-proved in this task.
- DC `work/gram-deletion-covariance-fee.md`: read completely. Its initial \(14/28/36\) fees are background and are explicitly not extended to the new positive-time measure.
- GL `work/gram-likelihood-forest-payment.md`: read completely. The general-graph likelihood identities and the forest \(\mathcal L(t)\le1\) statement are used in precisely their written scopes. The latter is used only in the stated forest corollary.
- MT `work/multilayer-fourth-tensor-transport.md`: read completely. The companion `review-multilayer-fourth-tensor-transport.md` was read at lines 1–260. These are background distinguishing the annealed model and its retained exterior ratio, not premises for AC13–AC23.
- `input/batch38-response-survey.md`: read completely for the existing actual relative lower and fixed-scale completion scope. Its peer proofs were not read or independently adopted here. `work/posterior-martingale-budget.md` was read at lines 385–530 for the actual cumulant generator and the known open upper direction.
- Primary DSS input: Jian Ding, Jian Song and Rongfeng Sun, *A New Correlation Inequality for Ising Models with External Fields*, arXiv:2107.09243v3, <https://arxiv.org/html/2107.09243v3>. The finite model, Theorem 1.1, Corollary 1.3 and mixed-field monotonicity warnings were personally checked at rendered lines 48–84. The paper's full induction proof was not re-audited. Only Corollary 1.3 is an external-paper premise here. FKG and zero-field domain comparison are inherited standard finite-Ising premises as in RP/DC/GL.
- Search-only results about Nishimori-line spin glasses, arbitrary-field Ursell bounds, and recent DSS extensions were not adopted as premises. No gauge-glass theorem was transferred to this experiment.
- AC10–AC23 were derived here in writing. The covariance lemma includes its own finite Langevin/Jacobian proof. No mathematical program, enumeration, simulation, symbolic checker, or numerical model was used. File hashes and readback checks do not count as mathematical verification.
- Author-side derivation is not an independent review. Any eventual reviewer must check the exact frozen bytes, the covariance resolvent, restoration of every pair normalizer, and the order of the summed spectral estimate.
