# DSS positivity and a uniform Gaussian-width comparison for the original susceptibility row

**Unit Ising 3.3.2. Formation author: /root/polarized_loss_route, with the finite-set and Gaussian-box deduction formed jointly with /root/polarized_loss_route/width_successor. Adopted 2026-10-12 UTC after complete independent review of author-v2 and actual full-report author acceptance. The [complete review and acceptance record](review-dss-positivity-and-uniform-gaussian-width-comparison.md) binds all editorial changes and the preserved formation history. The original non-Gaussian full conformal scaling-limit target remains OPEN.**

The polarized-root theorem PR gave a two-thirds native/bare-to-union first-mean comparison at the same actual subcritical coupling, with a retained golden-ratio change of Gaussian width. This manuscript pays that fixed-factor width cost. The additional published input is Ding--Song--Sun's covariance domination for arbitrary real external fields. Its curvature at zero makes the averaged union four-point kernel positive semidefinite. Combining that property with entrywise nonnegativity and the exact change of root proves a finite-set difference inequality. A Gaussian box sum then gives a width comparison uniform in the coupling and the scale.

The resulting native/bare-to-union comparison uses the original susceptibility endpoint density and the same Gaussian width. Its explicit positive constant is not claimed optimal. The proof concerns first means. It does not supply LNR's inverse-loss upper estimate.

The predecessor used below is the actually committed PR body at commit a4e9f441259957fb5fcd2d68e7991b6c25b81d58, canonical main blob 86eb446ad7bfada758cd105069faa973a5b4e3d4, in [polarized-root-loss-and-gaussian-width-bridge.md](https://github.com/TheorySwampland/ising-model/blob/a4e9f441259957fb5fcd2d68e7991b6c25b81d58/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/polarized-root-loss-and-gaussian-width-bridge.md). Its mathematical body is the independently reviewed author-v2, unchanged by canonical status and link edits. This manuscript is separate from that frozen body and from its completed review.

## 1. The actual model, component law, and result

Fix the genuine nearest-neighbor free zero-field Ising state on \(\mathbb Z^3\) at one coupling

\[
 0<\beta<\beta_c,\qquad
 G(x,y)=\langle\sigma_x\sigma_y\rangle_\beta,\qquad
 \chi=\sum_yG(0,y)<\infty.
 \tag{DG1}
\]

All current laws, original and hole correlations, and deletion losses in the proof remain at this beta. Put

\[
 w_R(x)=e^{-|x|^2/(2R^2)},\qquad
 W_R=\sum_xw_R(x),\qquad
 V_R=\sum_{i,j}w_R(i)w_R(j)G(i,j),
 \qquad R>0.
 \tag{DG2}
\]

These are full lattice Gaussians. No probe support cutoff is part of the conclusion.

Under the original independent sourced-plus-vacuum current law \(E_\beta^{0y,\varnothing}\), let \(C_{\rm nat}\) be the root component in the odd edges of the first current, \(C_{\rm bare}\) its positive-count root component, and \(C_{\rm union}\) the positive root component after adding the independent vacuum current. A repeated source pair means a vacuum current rooted at its marked physical vertex. The components satisfy

\[
 C_{\rm nat}\subseteq C_{\rm bare}\subseteq C_{\rm union}.
 \tag{DG3}
\]

The source-averaged deletion theorem ND, adopted by PR, supplies the genuine infinite laws and almost surely finite complete components at this fixed subcritical beta. For a realized complete component \(C\), use the actual induced free hole graph:

\[
 d_C(i,j)=G(i,j)-
  \mathbf1_{\{i,j\notin C\}}G_\beta^{\mathbb Z^3\setminus C}(i,j),
 \qquad
 \Delta_R(C)=\sum_{i,j}w_R(i)w_R(j)d_C(i,j).
 \tag{DG4}
\]

GKS gives \(0\le d_C(i,j)\le G(i,j)\), symmetry, and entrywise monotonicity as \(C\) grows. In particular \(0\le\Delta_R(C)\le V_R<\infty\). These are entrywise facts; no positive-semidefinite order of the deterministic matrix \(d_C\) is asserted.

The original susceptibility probability row and its unnormalized first means are

\[
 \overline\nu_\beta(F)
 =\frac1\chi\sum_yG(0,y)E_\beta^{0y,\varnothing}F,
 \qquad
 A_\rho(R;\beta)
 =\sum_yG(0,y)E_\beta^{0y,\varnothing}\Delta_R(C_\rho)
 =\chi\,\overline\nu_\beta(\Delta_R(C_\rho)).
 \tag{DG5}
\]

Native and bare use the first current in this same joint experiment; the vacuum is unused in their observables. The endpoint density is exactly \(G(0,y)/\chi\). The bounds above give

\[
 0\le A_{\rm nat}(R)\le A_{\rm bare}(R)
 \le A_{\rm union}(R)\le\chi V_R\le\chi W_R^2<\infty.
 \tag{DG6}
\]

Define

\[
 c_3(\alpha)=\frac1{e^3(2+\alpha\sqrt{2\pi})^6},
 \qquad \alpha\ge1,\qquad
 \varphi=\frac{1+\sqrt5}{2}.
 \tag{DG7}
\]

**Theorem.** For every actual \(0<\beta<\beta_c\), every \(R>0\), and every \(\alpha\ge1\),

\[
 \boxed{
 A_{\rm union}(R/\alpha;\beta)
       \ge c_3(\alpha)A_{\rm union}(R;\beta).
 }
 \tag{DG8}
\]

The constant is independent of beta and \(R\). With the nonnegative original single-four-source-current remainder \(\mathscr R_\rho\) defined in Section 7, for \(\rho\in\{\mathrm{nat},\mathrm{bare}\}\),

\[
 \boxed{
 A_\rho(R;\beta)\ge
 \frac{2c_3(\varphi)}3A_{\rm union}(R;\beta)
       +\frac13\mathscr R_\rho(R/\varphi;\beta).
 }
 \tag{DG9}
\]

Thus DG6 and DG9 give a universal positive same-width comparison for the original root-susceptibility first means. The coefficient obtained is \(2c_3(\varphi)/3\), not a claim that the same-width coefficient \(2/3\) has been proved.

## 2. The precise published input and its finite curvature consequence

The external input is Jian Ding, Jian Song and Rongfeng Sun, *A New Correlation Inequality for Ising Models with External Fields*, [arXiv:2107.09243v3](https://arxiv.org/abs/2107.09243v3), Corollary 1.3, equation (1.4). On a finite graph with nonnegative finite ferromagnetic couplings, it gives, for every real inhomogeneous field \(g\),

\[
 \operatorname{Cov}_g(\sigma_a,\sigma_b)
 \le \langle\sigma_a\sigma_b\rangle_0.
 \tag{DG10}
\]

We use dimensionless field coordinates, so a field \(tf\) adds \(t\sum_i f_i\sigma_i\) to the Gibbs exponent. No restriction on the signs of \(f\) is imposed.

Let \(X_f=\sum_i f_i\sigma_i\), with an arbitrary finite real vector \(f\). On this finite graph,

\[
 F_{ab,f}(t)=\operatorname{Cov}_{tf}(\sigma_a,\sigma_b)
 \tag{DG11}
\]

is analytic near zero and even by spin-flip symmetry. DG10 says it has a maximum at zero. Consequently \(F''_{ab,f}(0)\le0\). Finite log-partition differentiation gives

\[
 \begin{aligned}
 F''_{ab,f}(0)
 &=\kappa_4(\sigma_a,\sigma_b,X_f,X_f)\\
 &=\sum_{i,j}f_i f_j
 \bigl[
   G(a,b,i,j)-G(a,b)G(i,j)
   -G(a,i)G(b,j)-G(a,j)G(b,i)
 \bigr].
 \end{aligned}
 \tag{DG12}
\]

All repeated physical labels are included in this identity. In particular, defining the fully symmetric zero-field tensor

\[
 K_4(a,b,i,j)
 =G(a,b)G(i,j)+G(a,i)G(b,j)+G(a,j)G(b,i)
       -G(a,b,i,j)=-U_4(a,b,i,j),
 \tag{DG13}
\]

we obtain

\[
 \boxed{
 \sum_{i,j}f_i f_jH_{ab}(i,j)\ge0,\qquad
 H_{ab}(i,j)=\frac12K_4(a,b,i,j).
 }
 \tag{DG14}
\]

Thus \(H_{ab}\) is positive semidefinite on all real probes, not only nonnegative probes. This is a deduction from the named theorem DG10. A maximum at zero suffices; monotonicity along a signed-field ray is not used.

The credited fixed-pair union identity PR10 identifies this particular averaged kernel:

\[
 H_{ab}(i,j)=G(a,b)E^{ab,\varnothing}d_{C_{\rm union}}(i,j).
 \tag{DG15}
\]

The averaging is essential. DG14 does not establish positivity of a realized hole matrix, or of the analogous native or bare averaged matrices.

## 3. Genuine infinite susceptibility kernel and every summability step

At the fixed beta in DG1, define

\[
 Q_\beta(i,j)
 =\frac12\sum_yK_{4,\beta}(0,y,i,j)
 =\sum_yG(0,y)E_\beta^{0y,\varnothing}
                         d_{C_{\rm union}}(i,j).
 \tag{DG16}
\]

For clarity, the infinite construction has two separate steps. First, for fixed \(a,b\) and a finitely supported signed \(f\), exhaust the original lattice by finite free cubes containing the marks and the support of \(f\). Every fixed spin moment converges. Hence the finite quadratic inequality DG14 passes to \(H_{ab}^\infty\) at the same beta. This step differentiates only finite partition functions.

Second, PR's complete-component/free-hole passage gives DG15 in the actual infinite current law. In particular

\[
 0\le\frac12K_4(0,y,i,j)\le G(0,y)G(i,j).
 \tag{DG17}
\]

Thus the defining row in DG16 is absolutely convergent for each \(i,j\), with

\[
 0\le Q_\beta(i,j)\le\chi G(i,j).
 \tag{DG18}
\]

For a finitely supported signed \(f\), the complete absolute contraction satisfies

\[
 \frac12\sum_{y,i,j}
 |f_i f_jK_4(0,y,i,j)|
 \le\chi\sum_{i,j}|f_i f_j|G(i,j)<\infty.
 \tag{DG19}
\]

Summing the nonnegative quadratic forms DG14 in \(y\), with DG19 justifying the contraction and its order, proves

\[
 \boxed{
 \sum_{i,j}f_i f_jQ_\beta(i,j)\ge0
 \quad\hbox{for every finitely supported real }f.
 }
 \tag{DG20}
\]

The full Gaussian quadratic sum is also absolutely convergent: DG18 bounds it by \(\chi V_R\). Tonelli and DG16 identify it with the original union first mean:

\[
 \boxed{
 A_{\rm union}(R;\beta)
   =\sum_{i,j}w_R(i)w_R(j)Q_\beta(i,j).
 }
 \tag{DG21}
\]

This equality concerns complete components and genuine induced holes. It inherits PR's passage: finite complete component atoms converge before their free-hole correlations are passed, their bounded loss observables are controlled by the Gaussian majorant, and the exterior endpoint row is dominated by \(G(0,y)V_R\). No local-component substitute or infinite partition quotient is introduced here.

Every limit above holds after beta and each width are fixed. The constant in the final algebraic comparison will not involve chi; its uniformity does not require any uniform thermodynamic-limit passage as beta approaches criticality.

## 4. Exact changes of root

Translation invariance and full four-slot symmetry of the actual zero-field cumulant give

\[
 \begin{aligned}
 Q_\beta(i,j)
 &=\frac12\sum_yK_4(0,y,i,j)\\
 &=\frac12\sum_yK_4(-i,y-i,0,j-i)\\
 &=\frac12\sum_{y'}K_4(0,y',-i,j-i)
 =Q_\beta(-i,j-i).
 \end{aligned}
 \tag{DG22}
\]

The reindexing is justified by DG17. Exchanging the two probe slots also gives \(Q_\beta(i,j)=Q_\beta(j,i)\). These symmetries generate

\[
 Q_\beta(i,j)=Q_\beta(j,i)
            =Q_\beta(-i,j-i)=Q_\beta(-j,i-j).
 \tag{DG23}
\]

This is a change of the distinguished root among the three retained marked locations after summing the fourth one. It does not assert that \(Q_\beta\) is invariant under a common translation of its two displayed arguments.

For a useful nondegeneracy check, repeated-slot identities in DG13 give

\[
 Q_\beta(0,0)=\chi,\qquad
 Q_\beta(0,i)=Q_\beta(i,i)=\chi G(0,i).
 \tag{DG24}
\]

For example, \(K_4(0,y,i,i)/2=G(0,i)G(y,i)\). In particular \(A_{\rm union}(R)\ge\chi>0\) for every \(R>0\). The following argument uses DG18, DG20 and DG22; it needs no directional monotonicity or reflection inequality for \(K_4\).

## 5. Finite-set difference lemma

The next lemma is algebraic and applies to a kernel on any \(\mathbb Z^d\). Suppose \(Q\) is symmetric, entrywise nonnegative, positive semidefinite on finitely supported real vectors, and satisfies

\[
 Q(i,j)=Q(-i,j-i).
 \tag{DG25}
\]

For finitely supported \(f,g\), write

\[
 B_Q(f,g)=\sum_{i,j}f_i g_jQ(i,j),
 \qquad E(S)=B_Q(\mathbf1_S,\mathbf1_S)
 \quad(S\hbox{ finite}).
 \tag{DG26}
\]

Positive semidefiniteness gives the usual Cauchy--Schwarz inequality
\(B_Q(f,g)^2\le B_Q(f,f)B_Q(g,g)\), including zero-energy cases.

**Lemma.** For every finite \(S\subset\mathbb Z^d\),

\[
 \boxed{E(S)\le E(S-S).}
 \tag{DG27}
\]

**Proof.** Put \(D=S-S=-D\). The map \((i,j)\mapsto(-i,j-i)\) is injective from \(S\times S\) into \((-S)\times D\). Entrywise nonnegativity, DG25 and Cauchy--Schwarz yield

\[
 \begin{aligned}
 E(S)
 &=\sum_{i,j\in S}Q(-i,j-i)\\
 &\le B_Q(\mathbf1_{-S},\mathbf1_D)
 \le\sqrt{E(-S)E(D)}.
 \end{aligned}
 \tag{DG28}
\]

Apply the same argument to \(-S\), whose difference set is again \(D\):

\[
 E(-S)\le\sqrt{E(S)E(D)}.
 \tag{DG29}
\]

Let \(x=E(S)\), \(y=E(-S)\), and \(d_0=E(D)\). Then \(x^2\le yd_0\) and \(y^2\le xd_0\). If either \(x\) or \(y\) is zero, the two inequalities make both zero. Otherwise
\(x^4\le y^2d_0^2\le xd_0^3\), so \(x\le d_0\). The same holds for \(y\). This proves DG27, including an empty \(S\) or a zero \(d_0\). QED.

For every translate \(S\) of a fixed box, \(S-S\) is the same centered difference box. Hence DG27 bounds all translated box energies by one central energy. Spatial inversion invariance is not a premise.

## 6. Full Gaussian summation with an explicit all-width constant

For any kernel satisfying Section 5, set

\[
 A_Q(t)=\sum_{i,j}w_t(i)w_t(j)Q(i,j).
 \tag{DG30}
\]

Initially these nonnegative sums may be interpreted in the extended sense. The following proof also shows their finiteness whenever the finite entries of \(Q\) are finite.

**Gaussian lemma.** For every \(r>0\), \(R>0\),

\[
 \boxed{
 A_Q(R)\le
 e^d\left(2+\sqrt{2\pi}\frac Rr\right)^{2d}A_Q(r).
 }
 \tag{DG31}
\]

**Proof.** Choose

\[
 \ell=\lfloor r\rfloor+1,\qquad
 B_k=\ell k+\{0,\ldots,\ell-1\}^d,\quad k\in\mathbb Z^d,
 \qquad
 D=\{-(\ell-1),\ldots,\ell-1\}^d.
 \tag{DG32}
\]

The boxes partition the lattice, \(B_k-B_k=D\) for every \(k\), and \(\ell>r\) while \(\ell-1\le r\). This choice includes \(0<r<1\), when each box is a singleton and \(D=\{0\}\).

DG27 gives \(E(B_k)\le E(D)\). Cauchy--Schwarz and nonnegativity therefore give, for all \(k,l\),

\[
 0\le B_Q(\mathbf1_{B_k},\mathbf1_{B_l})
 \le\sqrt{E(B_k)E(B_l)}\le E(D).
 \tag{DG33}
\]

Let \(a_k=\sup_{x\in B_k}w_R(x)\). Entrywise domination, followed by DG33, yields

\[
 A_Q(R)
 \le \sum_{k,l}a_ka_l
                  B_Q(\mathbf1_{B_k},\mathbf1_{B_l})
 \le E(D)\left(\sum_k a_k\right)^2.
 \tag{DG34}
\]

The Gaussian and the boxes factor by coordinate. In one dimension the nonnegative intervals have nearest distances \(0,\ell,2\ell,\ldots\) from the origin. The negative intervals have nearest distances \(1,\ell+1,2\ell+1,\ldots\). Thus

\[
 \begin{aligned}
 \sum_{k\in\mathbb Z}
 \sup_{x\in\ell k+\{0,\ldots,\ell-1\}}
              e^{-x^2/(2R^2)}
 &\le 2+2\sum_{n\ge1}e^{-\ell^2n^2/(2R^2)}\\
 &\le 2+2\int_0^\infty e^{-\ell^2u^2/(2R^2)}\,du\\
 &=2+\sqrt{2\pi}\frac R\ell
 \le 2+\sqrt{2\pi}\frac Rr.
 \end{aligned}
 \tag{DG35}
\]

The decreasing Gaussian justifies the sum-to-integral bound. Coordinate factorization gives

\[
 \sum_{k\in\mathbb Z^d}a_k
 \le\left(2+\sqrt{2\pi}\frac Rr\right)^d<\infty.
 \tag{DG36}
\]

Meanwhile, for \(i,j\in D\),

\[
 |i|^2+|j|^2\le 2d(\ell-1)^2\le2dr^2,
 \qquad w_r(i)w_r(j)\ge e^{-d}.
 \tag{DG37}
\]

Consequently

\[
 A_Q(r)\ge e^{-d}E(D).
 \tag{DG38}
\]

Combine DG34, DG36 and DG38 to obtain DG31. All sums in DG34 can first be restricted to finitely many boxes and then passed by monotone convergence; DG36 makes the bound finite. If \(E(D)=0\), DG33--34 give \(A_Q(R)=0\) directly, so no division by a zero energy is needed. QED.

Apply DG31 to the actual \(Q_\beta\), using Sections 3--4, in dimension \(d=3\), with \(r=R/\alpha\). DG21 identifies both quadratic forms with the original union means. This proves DG8 for every beta in DG1 and every positive width. The constant depends only on the fixed width ratio and the dimension; no susceptibility or correlation-length estimate enters it.

## 7. Combining with the exact polarized budget

Here are the definitions and exact predecessor input needed for the nonnegative remainder in DG9. For a quartet of marked occurrences \((a,b,c,d)\), let

\[
 R_\rho(a,b,c,d)
 =G(a,b,c,d)\,
 P_{\beta,\rho}^{\{a\}\triangle\{b\}\triangle\{c\}\triangle\{d\}}
       (\hbox{all four occurrences in one component}),
 \tag{DG39}
\]

where the probability is the actual single original four-source current: its odd-edge connectivity for native, and its positive-count connectivity for bare. This experiment has no added vacuum current. Mark occurrences remain distinct as slots even when their physical locations repeat; only the parity boundary cancels repetitions.

With the first occurrence fixed at zero, set

\[
 \mathscr R_\rho(t;\beta)
 =\sum_{y,z,u}w_t(z)w_t(u)R_\rho(0,y,z,u).
 \tag{DG40}
\]

PR21--23 prove that this is the actual nonnegative single-four-source-current connection weight under its own normalized mark experiment, and that
\(0\le\mathscr R_\rho(t)\le A_{\rm union}(t)<\infty\).
Its mark normalizer is
\(\sum_{y,z,u}w_t(z)w_t(u)G(0,y,z,u)\);
the three Wick contractions bound it by
\(\chi V_t+2\chi W_t S_t\), where \(S_t=\sum_z w_t(z)G(0,z)\).
Thus DG40 is a genuine convergent current quantity.

PR's finite tensor and full-component passage give, exactly,

\[
 A_\rho(t)+2B_\rho(t)
       =2A_{\rm union}(t)+\mathscr R_\rho(t),
 \qquad
 B_\rho(t)=\sum_yG(0,y)E_\beta^{0y,\varnothing}
       \sum_{i,j}w_t(i)w_t(j-i)d_{C_\rho}(i,j).
 \tag{DG41}
\]

The nonseparable probe in DG41 is the result of exact pair exchange and translation of the entire component and its induced hole. Thus the displayed \(B_\rho\) is already under the original endpoint row, rather than a Gaussian-reweighted endpoint law.

The elementary quadratic envelope

\[
 |i|^2+|j-i|^2\ge
 \varphi^{-2}(|i|^2+|j|^2)
 \tag{DG42}
\]

gives \(B_\rho(t)\le A_\rho(\varphi t)\). Gaussian monotonicity also gives \(A_\rho(t)\le A_\rho(\varphi t)\). Bounding all three left terms of DG41 by \(A_\rho(\varphi t)\) is exactly PR31--32:

\[
 A_\rho(R;\beta)
 \ge\frac23 A_{\rm union}(R/\varphi;\beta)
       +\frac13\mathscr R_\rho(R/\varphi;\beta).
 \tag{DG43}
\]

Apply the newly proved DG8 with \(\alpha=\varphi\) to the first term of DG43. This proves DG9. Every current and every hole correlation in this combination uses the original beta.

The present result pays the fixed-factor mean comparison left open by PR. It does not identify the transported probe with the original Gaussian probe, or prove PR's sharper same-width condition \(B_\rho(R)-A_\rho(R)\le\mathscr R_\rho(R)/2\). No such identification or sharper condition is needed for the positive coefficient in DG9.

## 8. Literal susceptibility and LNR normalizations

Dividing DG9 by the same actual chi gives the probability-row form

\[
 \overline\nu_\beta(\Delta_R(C_\rho))
 \ge\frac{2c_3(\varphi)}3
            \overline\nu_\beta(\Delta_R(C_{\rm union}))
       +\frac{\mathscr R_\rho(R/\varphi;\beta)}{3\chi}.
 \tag{DG44}
\]

To use the result at LNR's original pair \((R,s)\), take \(R\ge1\), \(s>0\), and the admissible range \(\beta_R(s)\in(0,\beta_c)\). Keep precisely

\[
 X_R=\sum_xw_R(x)\sigma_x,\qquad
 C_R=\langle X_R^2\rangle_{\beta_c},\qquad
 \lambda_R=C_R/W_R,\qquad
 \beta=\beta_R(s)=\beta_c-\frac{s}{6\lambda_R}\in(0,\beta_c).
 \tag{DG45}
\]

The critical \(C_R\) and \(\lambda_R\) are deterministic normalizers. With the original finite measure and normalized loss

\[
 \nu_R^s(F)=\frac1{\lambda_R}
       \sum_yG_\beta(0,y)E_\beta^{0y,\varnothing}F,\qquad
 D_R(s)=\nu_R^s(1)=\frac{\chi(\beta_R(s))}{\lambda_R},
 \qquad
 r_{\rho,R}=\frac{\Delta_R(C_\rho)}{C_R},
 \tag{DG46}
\]

DG9 becomes

\[
 \boxed{
 \nu_R^s(r_{\rho,R})
 \ge\frac{2c_3(\varphi)}3\nu_R^s(r_{{\rm union},R})
       +\frac{\mathscr R_\rho(R/\varphi;\beta_R(s))}
                    {3\lambda_R C_R}.
 }
 \tag{DG47}
\]

Both main loss observables now have the original width \(R\), the original beta, and the original denominator \(C_R\). The retained single-four-source-current remainder has the stated smaller probe, evaluated at that same beta and divided by the original \(\lambda_R C_R\). The row has total mass \(\chi/\lambda_R\), not one.

For completeness, the width comparison itself reads

\[
 \nu_R^s\!\left(
       \frac{\Delta_{R/\alpha}(C_{\rm union})}{C_R}
             \right)
 \ge c_3(\alpha)\nu_R^s(r_{{\rm union},R}).
 \tag{DG48}
\]

This formula uses \(\beta_R(s)\) on both sides. Neither \(\beta_{R/\alpha}(s)\) nor \(C_{R/\alpha}\) is substituted.

LNR's inverse-loss quantity remains

\[
 J_R(s)=\nu_R^s(r_{{\rm union},R}^{-1/2}).
 \tag{DG49}
\]

DG47 is a first-mean lower comparison under the actual original law. It supplies no upper estimate of DG49 and no distributional control of loss near zero. M's saturated small-loss sector and D's joint cardinality/loss term retain their original unpaid requirements.

## 9. Sources, direct reading, formation, and claim boundary

The mathematical dependencies are the named DSS theorem DG10 and the already adopted current statements in ND/PR. All subsequent positivity, finite-set, Gaussian-summation, and same-width deductions used here are displayed above.

- **DSS primary input.** [Versioned primary PDF](https://arxiv.org/pdf/2107.09243v3) and [official HTML](https://arxiv.org/html/2107.09243v3), Corollary 1.3 (1.4). The author directly read the model setup, Theorem 1.1, Corollary 1.3 and Remarks 1.2--1.5 on PDF pages 1--3, and the complete proof of Corollary 1.3 on PDF page 10. The long induction proving Theorem 1.1, later mixing proofs, and Appendix A were not completely read or independently re-proved. DG10 is adopted as a named published theorem at that explicit reading boundary. DG12--14 are the author's finite differentiation consequence.
- **PR.** The entire frozen author-v2 and entire independent review were read and explicitly accepted before this successor. The actual canonical commit and main blob are pinned in the introduction. PR10 supplies DG15; PR12--24 supply the original infinite laws, holes, row, and remainder; PR26 and PR31--32 supply DG41--43. Its full-component passage credits ND. No previous PR review is counted as a review of the additional DSS input or the present deductions.
- **ND.** [Source-averaged component-deletion loss](https://github.com/TheorySwampland/ising-model/blob/dc6a6f516a9ce0f60e74960741ea5f6bef78e5cb/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/source-averaged-component-deletion-loss.md), actually committed at dc6a6f516a9ce0f60e74960741ea5f6bef78e5cb, canonical main blob 027d0788db1f93ab6521018840646a2b10378eaa. The author previously read its whole formed manuscript, whole independent review, and actual author acceptance. Its credited EFNR/NW union identity and fixed-subcritical current passage are used at that declared adoption scope.
- **Original quantities.** The complete [LNR](https://github.com/TheorySwampland/ising-model/blob/070dcdf05c3784093e896738009e50a0c6670f56/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/log-normalizer-inverse-deletion-loss.md), [M](https://github.com/TheorySwampland/ising-model/blob/80e2969926265851f53d26d7af094d17e7e9d9b9/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/monotone-magnetic-loss-envelope.md), and [D](https://github.com/TheorySwampland/ising-model/blob/80e2969926265851f53d26d7af094d17e7e9d9b9/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/magnetic-small-loss-and-vertex-envelope.md) were directly read during formation of PR. DG45--49 retain their actual critical variance, lambda, coupling, susceptibility mass, and inverse-loss definition.

The finite-set difference argument and Gaussian box sum were formed with the child author in [the complete support note](../input/psd-gaussian-width-formation.md). The parent author supplied the DSS source check and curvature/passage. Root supplied corroborating formation feedback, including a separate trilinear route, and checked the finite-set and box argument. These are author-side contributions, not independent review votes. The support note's external input is explicitly supplied by the parent author; it does not claim another direct DSS reading.

After PR acceptance and before the DSS lookup, a small exploratory finite-spin calculation inspected eigenvalues on a free \(2\times2\times2\) cube at four positive uniform couplings and on twelve inhomogeneous positive-coupling versions. That experiment motivated the source lookup. It was not a proof, a critical-lattice calculation, or a verification of the later width theorem. No separate script or raw-output artifact was retained; its contemporaneous account is in [the DSS formation checkpoint](../input/dss-fourpoint-kernel-formation.md). The present proof is analytic and uses no numerical eigenvalue assertion, numerical constant, current cutoff, or simulation premise. The earlier checkpoint's open-width status is historical; the present proof supplies the subsequent deduction.

The Schur-complement matrix bound \(Q\succeq\chi G(0,\cdot)\otimes G(0,\cdot)\), mentioned in that checkpoint, is not used to pay the width ratio. Root reports that its scalar Gaussian consequence was already obtained by a single-site GHS argument in parallel root-kernel work. No novelty is claimed for that earlier scalar Gaussian consequence. The bounded progress claimed here is DG8 and its original-row same-width consequences DG9 and DG47, relative to the pinned PR gap; no literature-wide novelty claim is made.

The theorem does not transfer positive semidefiniteness to native, bare, or deterministic hole kernels. It does not prove the sharp same-width \(2/3\) coefficient, an inverse-loss upper bound, a positive critical Binder floor, field normalization, uniqueness of the full scaling law, or OS/Möbius/SCT covariance. The original non-Gaussian full conformal scaling-limit target remains OPEN.

All author writes for this successor are confined to the authorized intake/polarized_loss_route directory. Root AGENTS.md was read; AGENTS2.md was not opened. No peer file, commit, forum post, or remote write is made by this manuscript's author. The frozen PR body is unchanged. A new independent whole-manuscript review and the formation author's subsequent actual full-report acceptance are completed and preserved in the accompanying canonical record. Publication and published-body verification are separately reported acts.
