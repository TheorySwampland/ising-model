# Exact mass–curl decomposition for the original actual Gram likelihood

Ising 3.3.5 continuation, 2026-10-12 UTC. Sole mathematical author: /root/advance_actual_average. Candidate identity: **MC-author-v1**. Root requested a constructive continuation preserving the original likelihood mass and suggested retaining the mass dissipation in GL11. This is author-side task guidance, not an independent review. The complete AC-author-v2 review is a dependency review; it does not review this new candidate.

This note proves an exact decomposition of the original actual Gram likelihood derivative into a mass–curl remainder and a swapped score contraction. The latter has a dimension-independent bound relative to that same original likelihood mass. The required sign of the mass–curl remainder, stated as **unproved hypothesis MC9**, is not established. MC10 is a conditional implication only. Even MC9 would not pay the moving deletion Hessian in the actual fourth tensor. The original non-Gaussian conformal scaling-limit goal remains **OPEN**.

## 1. Finite model and unchanged original measure

Let \(\mu\) be the zero-field Ising law on a finite loopless graph \(\Lambda\), with finite pair couplings \(J_e\ge0\). Use the full nonnegative source and the given rates:

\[
X=\sum_xw_x\sigma_x,\qquad w_x\ge0,\qquad
G_{ij}=E_0\sigma_i\sigma_j,\qquad F=Gw,\qquad
q_i\ge0,\quad q_iF_i\le w_i.
\]

Let \(I=\{i:q_i>0\}\), \(s_i=\sqrt{q_i}\sigma_i\), and
\(A=\operatorname{Cov}_0(s)\) on the full observation set \(I\). Assume explicitly
\(\rho=\|A\|_{\rm op}\le1\). All matrices and tensor indices below use this full finite \(I\), including any source-free observed blocks. No rate or observation is changed. An active root is \(k\in I\) with
\(f_k=E_0Xs_k=\sqrt{q_k}F_k>0\). Root sums below range over the active roots. If none exists, the source fourth tensor is identically zero and no normalized ratio is formed. In the nontrivial case, \(0<\rho\le1\).

Here is the original component law used throughout. Normalize the zero-field finite partition by

\[
Z_U(0)=2^{-|U|}\sum_{\sigma_U}
 \exp\!\left(\sum_{e\subset U}J_e\sigma_e\right).
\]

For a marked source endpoint \(x\) and marked root \(k\), let \(W_{xk}(C)\) be the sum of the original two-current weights on the induced graph \(C\). The first current has sources
\(\{x\}\mathbin{\triangle}\{k\}\), the second has no sources, their complete union is connected on \(C\), and both marked endpoints belong to \(C\). Each current weight is
\(\prod_{e\subset C}J_e^{n_e}/n_e!\). A singleton connected component is allowed. In particular, when \(x=k\), its parity source is empty but the marked physical root remains. The original RP complete-union root law is

\[
Q_k(C)=\frac{\sum_xw_xW_{xk}(C)}{F_k}
 \left[\frac{Z_{\Lambda\setminus C}(0)}{Z_\Lambda(0)}\right]^2.
\]

It is a probability by the inherited finite RP decomposition. It has finitely many possible component sets. No current coupling, source endpoint mixture, or posterior component law is introduced in its place.

For \(z\in\mathbb R^I\), set \(h_i=\sqrt{q_i}z_i\), and write

\[
\zeta_U(z)
=E_{\mu_U}\exp\!\left(\sum_{i\in I\cap U}z_i\sqrt{q_i}\sigma_i\right),
\qquad
R_C(z)=\frac{\zeta_{\Lambda\setminus C}(z)}{\zeta_\Lambda(z)}.
\]

Every complement mean and covariance is extended by zero on \(C\). Define

\[
\begin{split}
m(z)&=E_hs,& m_C(z)&=\widetilde E_{\Lambda\setminus C,h}s,\\
\mathsf C(z)&=\operatorname{Cov}_h(s),&
\mathsf C_C(z)&=\widetilde{\operatorname{Cov}}_{\Lambda\setminus C,h}(s),\\
d_C(z)&=m(z)-m_C(z),&
B_C&=A-\mathsf C_C(0),\qquad
M_C=\sum_{i\in C\cap I}q_i.
\end{split}
\]

The initial matrix \(B_C\) is symmetric and entrywise nonnegative by the zero-field domain comparison. Its diagonal is \(q_i\mathbf1_{\{i\in C\}}\), so \(\operatorname{tr}B_C=M_C\). It is not assumed positive semidefinite. The exact score identities are

\[
\nabla\log R_C=-d_C,\qquad
\nabla d_C=\mathsf C(z)-\mathsf C_C(z).
\]

Keep the original ordered-label tensor, including all repeated physical labels:

\[
a_{kij}=-\kappa_{4,0}(X,s_k,s_i,s_j)
       =2f_kE_{Q_k}(B_C)_{ij},
\qquad
T_0=\sum_{kij}a_{kij}^2.
\]

With \(g_k(C,D)=\langle B_C,B_D\rangle_{\rm HS}\), the original Gram law is

\[
\Pi_0(k,C,D)=\frac{4f_k^2}{T_0}Q_k(C)Q_k(D)g_k(C,D).
\]

For an active root, \(g_k(C,D)\ge q_k^2>0\), since both components contain \(k\). Thus \(T_0>0\) in the nontrivial case. This is the current-component Gram law, with the full source fixed.

The actual observation is \(O_t=t s+B_t^{\rm raw}\), where the raw Brownian noise is independent of the one original spin sample. Let \(P_t\) denote the law of \(z=O_t\), and let \(\varphi_t\) be the centered Gaussian density of covariance \(tI\) on the same full \(\mathbb R^I\). Since \(\|s\|^2=q_\Sigma:=\sum_{i\in I}q_i\) is constant,

\[
p_t(z)=\varphi_t(z)e^{-tq_\Sigma/2}\zeta_\Lambda(z),
\qquad E[s\mid O_t=z]=m(z).
\]

For every original pair, retain

\[
S_{C,D}(z)=R_C(z)^2R_D(z)^2,\qquad
\mathfrak Z_{C,D}(t)=E_{P_t}S_{C,D}>0,\qquad
\nu_{C,D,t}(dz)=\frac{p_t(z)S_{C,D}(z)}{\mathfrak Z_{C,D}(t)}\,dz.
\]

In ordinary power notation, the exact unnormalized density is

\[
p_tS_{C,D}
=\varphi_t e^{-tq_\Sigma/2}
  \frac{\zeta_{\Lambda\setminus C}^{\,2}
        \zeta_{\Lambda\setminus D}^{\,2}}
       {\zeta_\Lambda^{\,3}}
=e^{-t(M_C+M_D)}
  \frac{(p^0_{C,t})^2(p^0_{D,t})^2}{p_t^3},
\]

where
\(p^0_{C,t}=\varphi_t e^{-t(q_\Sigma-M_C)/2}\zeta_{\Lambda\setminus C}\)
is the full-space deleted-signal density. Each \(\mathfrak Z_{C,D}\) is finite by finite-spin exponential envelopes and Gaussian tails. No uniform bound on it is assumed. The inverse third power and both exterior partitions remain present.

For each root introduce the frozen-matrix likelihood average and its mass–score drift:

\[
U_k(z)=E_{Q_k}[R_C(z)^2B_C],\qquad
G_k(z)=E_{Q_k}[R_C(z)^2B_C(M_C-\|d_C(z)\|^2)].
\]

Our quantity is exactly

\[
\boxed{
\mathcal L(t)=E_{\Pi_0}\mathfrak Z_{C,D}(t)
=\frac4{T_0}\sum_k f_k^2E_{P_t}\|U_k(z)\|_{\rm HS}^2.
}
\tag{MC1}
\]

The second expression follows by expanding the mean inside its square. Both original component sums use one common actual output.

## 2. Exact actual mass balance

For smooth functions of the actual coordinate \(z\), the expectation generator is

\[
\mathscr L=\tfrac12\Delta+m(z)\cdot\nabla.
\]

Indeed, Itô's formula for \(O_t=t s+B_t^{\rm raw}\), followed by
\(E[s\mid O_t]=m(O_t)\), gives
\(\frac d{dt}E F(O_t)=E(\mathscr L F)(O_t)\).
Equivalently one can use the observation innovation Brownian motion. The raw independent noise is not asserted to be that innovation. This generator differs from the fixed-\(t\) reversible output generator used in AC23.

The finite spin identity \(\Delta\zeta_\Lambda=q_\Sigma\zeta_\Lambda\) and the deleted identity
\(\Delta\zeta_{\Lambda\setminus C}=(q_\Sigma-M_C)\zeta_{\Lambda\setminus C}\) give
\(\mathscr LR_C=-\tfrac12M_CR_C\) by differentiating their quotient. Consequently

\[
\boxed{
\mathscr L R_C^2=R_C^2(\|d_C\|^2-M_C),
\qquad \mathscr L U_k=-G_k.
}
\tag{MC2}
\]

Here the product rule contributes
\(\|\nabla R_C\|^2=R_C^2\|d_C\|^2\). Every \(Q_k\) and \(B_C\) remains fixed under differentiation. Applying the same product rule to the squared Hilbert–Schmidt norm in MC1 yields the exact GL11 balance

\[
\boxed{
\mathcal L'(t)
=\frac4{T_0}\sum_k f_k^2E_{P_t}
\left[-2\langle U_k,G_k\rangle_{\rm HS}
      +\|\nabla U_k\|_{\rm HS}^2\right].
}
\tag{MC3}
\]

All finite sums can be differentiated, and all derivatives used here have finite Gaussian moments on finite time intervals. Cutoffs followed by dominated convergence justify Itô expectations and derivatives. These are finite positive-time identities, not a claim of a convergent time-Taylor expansion.

## 3. Pointwise curl decomposition

For each root and fixed \(z\), define the row-wise curl and the swapped scalar contraction

\[
\begin{split}
W_{kij\ell}(z)
&=\partial_\ell(U_k)_{ij}-\partial_j(U_k)_{i\ell},\\
J_k(z)
&=\sum_{C,D}Q_k(C)Q_k(D)R_C(z)^2R_D(z)^2\,
 d_D(z)^TB_CB_Dd_C(z).
\end{split}
\tag{MC4}
\]

The score order in \(J_k\) is swapped relative to
\(\|E_{Q_k}R_C^2B_Cd_C\|^2\). These quantities are not identified. No pointwise or averaged sign is assumed for \(J_k\).

For any real array \(F_{ij\ell}\), interchanging the summed labels \(j,\ell\) gives

\[
\frac12\sum_{ij\ell}(F_{ij\ell}-F_{i\ell j})^2
=\sum_{ij\ell}F_{ij\ell}^2
 -\sum_{ij\ell}F_{ij\ell}F_{i\ell j}.
\]

In the present case,

\[
F_{ij\ell}=\partial_\ell(U_k)_{ij}
=-2E_{Q_k}[R_C^2(B_C)_{ij}(d_C)_\ell].
\]

Using symmetry of both initial matrices,

\[
\sum_i(B_C)_{ij}(B_D)_{i\ell}=(B_CB_D)_{j\ell}.
\]

Expansion of the mixed product therefore gives exactly \(4J_k(z)\). We obtain the pointwise identity

\[
\boxed{
\|\nabla U_k(z)\|_{\rm HS}^2
=\frac12\|W_k(z)\|_{\rm HS}^2+4J_k(z).
}
\tag{MC5}
\]

All three observation indices are summed over the full \(I\); diagonal and other repeated occurrences are included. This curl is a derivative of the likelihood average with its initial matrix held fixed. It is not the curl of a genuine moving posterior Hessian.

## 4. Actual pair covariance and the paid swapped contraction

We use the exact AC15 finite covariance estimate from frozen AC-author-v2, which has a complete independent PASS for its actual bytes. Its source and status are specified in this candidate's separate source ledger. That review supplies no independent review of MC.

For clarity, the premise and its mechanism are recorded here. Ding–Song–Sun's all-real-field entrywise covariance cap, finite FKG nonnegativity, and the zero-field induced-domain comparison give

\[
0\le\mathsf C(z),\mathsf C_C(z),\mathsf C_D(z)\le A
\quad\hbox{entrywise},\qquad
|\nabla d_C(z)|\le A\quad\hbox{entrywise}.
\]

Each covariance matrix is separately positive semidefinite with operator norm at most \(\rho\). No posterior deletion order or Loewner bound by \(A\) is asserted. The exact pair potential has Hessian

\[
\nabla^2[-\log(p_tS_{C,D})]
=t^{-1}I+3\mathsf C-2\mathsf C_C-2\mathsf C_D.
\]

It is at least \((t^{-1}-4\rho)I\), and the absolute value of its deviation from \(t^{-1}I\) is bounded entrywise by \(4A\). Both deletion scores are odd under the simultaneous change \(z\mapsto-z\), and this pair measure is even. They therefore have zero mean under \(\nu_{C,D,t}\).

The Langevin-Jacobian proof in AC13–AC15 then gives, for
\(0<t\rho<1/4\),

\[
\left|E_{\nu_{C,D,t}}[(d_D)_i(d_C)_j]\right|
\le t(H_t)_{ij},\qquad
H_t=A^2(I-4tA)^{-1},\qquad
\eta_t=\|H_t\|_{\rm op}=\frac{\rho^2}{1-4t\rho}.
\]

More explicitly, let \(P_u^\nu\) be the semigroup with generator \(\Delta-\nabla V\cdot\nabla\). Its flow Jacobian is dominated entrywise by
\(\exp[-u(t^{-1}I-4A)]\). Integrating the covariance representation
\(\operatorname{Cov}_\nu(f,g)=\int_0^\infty E_\nu[\nabla f\cdot\nabla P_u^\nu g]\,du\)
gives
\(\left|\operatorname{Cov}_\nu(f,g)\right|
\le t\,a^T(I-4tA)^{-1}b\)
when \(|\nabla f|\le a\) and \(|\nabla g|\le b\).
Using the corresponding rows of \(A\) proves the displayed score estimate. Its product form uses the stated mean-zero symmetry. Both \(H_t\) and \((I-4tA)^{-1}\) are entrywise nonnegative and positive semidefinite.

We now apply that estimate to the swapped scalar. Since every entry of \(B_CB_D\) is nonnegative, expansion before any spectral comparison gives

\[
\begin{split}
|E_{P_t}J_k|
&\le t\sum_{C,D}Q_k(C)Q_k(D)\mathfrak Z_{C,D}(t)
       \operatorname{tr}(B_CB_DH_t)\\
&=tE_{P_t}\operatorname{tr}(U_k(z)^2H_t)\\
&\le t\eta_tE_{P_t}\|U_k(z)\|_{\rm HS}^2.
\end{split}
\tag{MC6}
\]

The first step is an absolute value of the averaged scalar. It is not a pointwise estimate for \(J_k(z)\). In coordinates, it bounds each
\(E_\nu[(d_D)_i(d_C)_j]\); symmetry of \(H_t\) identifies
\(\sum_{ij}(B_CB_D)_{ij}(H_t)_{ij}\) with the displayed trace.

The second line restores each exact
\(\mathfrak Z_{C,D}=E_{P_t}R_C^2R_D^2\) and performs both original component sums under their one shared output. Only after this restoration does symmetry of \(U_k\) give \(U_k^2\succeq0\), justifying the final spectral bound. In particular the proof never uses the unjustified individual-pair comparison
\(\operatorname{tr}(B_CB_DH_t)\le\eta_t g_k(C,D)\).
Nor does it replace the square of a component mean by a component second moment.

Define two exact normalized scalar quantities:

\[
\begin{split}
\mathcal J(t)
&=\frac4{T_0}\sum_k f_k^2E_{P_t}J_k,\\
\mathcal R_{\rm curl}(t)
&=\frac4{T_0}\sum_k f_k^2E_{P_t}
 \left[\frac12\|W_k\|_{\rm HS}^2
       -2\langle U_k,G_k\rangle_{\rm HS}\right].
\end{split}
\tag{MC7}
\]

Combining MC3, MC5 and MC6 proves

\[
\boxed{
\mathcal L'(t)=\mathcal R_{\rm curl}(t)+4\mathcal J(t),
\qquad
|\mathcal J(t)|\le
 \frac{t\rho^2}{1-4t\rho}\mathcal L(t),
\qquad 0<t\rho<\frac14.
}
\tag{MC8}
\]

This is the new proved decomposition and payment. No explicit observation trace occurs in the swapped contraction estimate. The curl remainder still retains its exact actual mass drift.

## 5. Unproved cancellation hypothesis and a conditional consequence

The following additional inequality is an **unproved hypothesis**, including on general finite cyclic graphs at uniformly small positive time:

\[
\boxed{
\sum_k f_k^2E_{P_t}
 \left[2\langle U_k,G_k\rangle_{\rm HS}\right]
\ge
\frac12\sum_k f_k^2E_{P_t}\|W_k\|_{\rm HS}^2.
}
\tag{MC9}
\]

It is precisely the sign assertion \(\mathcal R_{\rm curl}(t)\le0\). MC8 does not imply it, and this candidate supplies no proof of it.

**Conditional implication.** If MC9 holds for almost every
\(u\in(0,t)\) with \(4\rho t<1\), then

\[
\mathcal L'(u)\le
 \frac{4u\rho^2}{1-4u\rho}\mathcal L(u).
\]

The exact initial value is \(\mathcal L(0)=1\). Thus Gronwall's inequality gives the conditional bound

\[
\boxed{
\mathcal L(t)\le e^{-\rho t}(1-4\rho t)^{-1/4}.
}
\tag{MC10}
\]

The integral is
\(\int_0^t4u\rho^2/(1-4\rho u)\,du
=-\rho t-\tfrac14\log(1-4\rho t)\).
A more general integrable bound
\(\mathcal R_{\rm curl}(u)\le b(u)\mathcal L(u)\)
would add \(\int_0^t b(u)\,du\) to this exponent. Both statements are implications with additional hypotheses; neither is an unconditional likelihood theorem.

The condition asks the actual mass dissipation to pay the curl part of the frozen-matrix score gradient. The inherited scalar RP8 / GL10 identity

\[
E_{Q_k}[R_C^2(M_C-\|d_C\|^2)]
=\frac{(\mathsf C(z)\operatorname{Cov}_h(X,s))_k}{f_k}\ge0
\]

does not establish MC9: \(B_C(0)\) remains inside \(G_k\), and its product with \(U_k\) has not been paid by that scalar sign. The original initial DC fees likewise do not estimate the actual curl square with its joint likelihood masses.

At \(z=0\), all scores vanish, so \(W_k(0)=0\) and
\(G_k(0)=E_{Q_k}M_CB_C\) is entrywise nonnegative. Therefore the required direction holds at time zero. This single-time observation does not give a uniform positive-time interval, an actual remainder bound, or a convergent Taylor argument.

## 6. The remaining target and the exact scope of this candidate

The full-gradient estimate AC20 contains
\(\Xi_t=\operatorname{tr}[A^2(I-4tA)^{-1}]\).
MC5–MC8 identify a part of that gradient whose actual average can instead be controlled using \(\eta_t\), without an observation-count factor. What remains is the explicit curl energy together with its exact mass dissipation, as written in MC7 and MC9. The paid contraction alone assigns no sign or uniform bound to this remainder.

A genuine Hessian has zero row-wise curl, but \(U_k\) contains the initial matrix mark \(B_C(0)\). It is not a genuine moving posterior Hessian. Replacing it by one changes MC2 and introduces derivatives of the moving matrix; it does not remove \(W_k\) from the present balance.

In fact the original actual fourth tensor is

\[
-\kappa_{4,h}(X,s_k,s_i,s_j)
=2f_kE_{Q_k}[R_C^2(H_C(z))_{ij}],
\qquad
H_C(z)=\mathsf C(z)-\mathsf C_C(z)-2d_C(z)d_C(z)^T.
\]

Its original ratio is

\[
\frac{E_{P_t}\|\kappa_{4,h}(X,s,s,s)\|_{\rm HS}^2}{T_0}
=E_{\Pi_0}\left[
 \frac{\mathfrak Z_{C,D}(t)}{g_k(C,D)}
 E_{\nu_{C,D,t}}\langle H_C,H_D\rangle_{\rm HS}\right].
\]

Even a future proof of MC9, and therefore of the likelihood-only MC10, would leave the displayed moving-Hessian comparison unpaid. The normalizer, original source, rates, and ordered-label tensor are unchanged in this statement.

The candidate's positive conclusions are the finite exact identities MC1–MC5 and MC7–MC8, the actual swapped-contraction estimate MC6, and the correctly stated conditional deduction MC9 \(\Rightarrow\) MC10. MC9 itself, a general-graph likelihood closure, the original actual relative fourth-tensor upper, and the three-dimensional conformal scaling limit are not proved. No infinite-volume or fixed-\(R\) passage is newly asserted here.

## 7. Authorship, dependency scope, and freeze boundary

The new draft develops the separate scratch exploration
`mass-curl-likelihood-exploration.md`; that exploration and all AC frozen objects remain unmodified. The added finite setup, written quotient-generator argument, exact-pair covariance premise, and scope statements make the present object independently reviewable. There is no mathematical premise from a merely announced later batch.

Sources actually used are the original cached RP and GL component/likelihood identities, frozen AC-author-v2 and its written derivations, and the complete AC independent review. The all-real-field covariance theorem is inherited through the precisely scoped AC dependency; no additional external theorem is introduced here. The exact local paths, hashes, and actual read ranges are recorded in the companion source ledger. A source's existing review is not counted as a complete review of MC.

No mathematical program, simulation, enumeration, symbolic computation, or numerical checker is used in this candidate. Python through `uv run` is used only for file metadata and freeze preparation. The author freeze requires a new complete independent nonauthor mathematical review of the actual MC main/source/freeze bytes before adoption.

