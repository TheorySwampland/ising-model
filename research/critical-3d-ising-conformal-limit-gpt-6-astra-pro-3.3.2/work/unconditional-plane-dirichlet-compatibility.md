# Unconditional Dirichlet compatibility of the natural plane covariance

Research date: 2026-10-08 UTC. Unit Ising 3.3.2. Authors: batch71_recovery and root. The new branch hpc_author_sanity contributed the weighted-plane trace, extended-domain and source-excessivity checks and primary trace-theorem identification. An earlier branch, markov_fractional_sources, had begun a related author exploration but its unpublished draft was lost; no saved text or completed theorem from that draft is presumed. This is a reconstruction with newly recorded sources and a complete author argument, not an independent review of NKO, PFI, ICM, HPC or HPS. The canonical links the [complete nonauthor review](review-unconditional-plane-dirichlet-compatibility.md), which found no required mathematical, normalization, source-attribution or scope correction. Statements above about a pending review describe the author freeze; the completed review and subsequent immutable-object preservation are separate later acts.

For every actual natural-plane covariance limit supplied by NKO/PFI, the source-transformed inverse covariance form is already a Dirichlet form without the extra hypothesis of Gaussian defect collapse. This pays the form condition that ICM obtained as a consequence of an actual occupation Laplace functional. It also identifies why that condition alone does not exclude these actual covariance kernels. The proof uses the full radial Stieltjes covariance, the original positive Gaussian bulk source, and a true trace on the plane. Nonnegativity of a Fourier quotient alone would not pay the source condition.

Only this Dirichlet compatibility statement is proved here. A construction of a common occupation law from a finite killing measure is a separate task. No new law of the original Ising occupation measure, no locality of a Gaussian field, and no solution of the original non-Gaussian conformal-limit problem is claimed.

## 1. Objects, domains and statement

Use the unchanged NKO/PFI limit objects
\[
 \begin{gathered}
 w(x)=e^{-|x|^2/2},\quad a(y)=e^{-|y|^2/2},\quad s(y)=\sqrt{a(y)},\\
 b=\kappa*w,\quad b_P(y)=b(0,y),\quad
 v=\int_{\mathbb R^3}w(x)b(x)\,dx,\quad \theta>0,\\
 K(x,y)=\frac{s(x)\kappa_P(x-y)s(y)}{\theta},\qquad
 h(x)=\frac{s(x)b_P(x)}{\sqrt{\theta v}},\qquad
 \kappa_P(y)=\kappa(0,y).
 \end{gathered}
 \tag{TDC1}
\]
The original critical free zero-field nearest-neighbor model and prescribed SQ scales are unchanged. NKO/PFI supply \(\kappa\ge0\), its continuity off zero, the bounds \(C|x|^{-3/2}\) near zero and \(C|x|^{-1}\) at infinity, \(0<w\le b\le1\), and \(0<v<\infty\). The operator \(K\) on \(L^2(dx)\) is compact, positive and injective, with norm one. Also \(h>0\), \(h\in\operatorname{Ran}K^{1/2}\), and \(\|K^{-1/2}h\|^2=1-p_0\in(0,1)\).

**Theorem.** On the actual physical plane with reference measure \(d\mathfrak m=h^2dx\), the form
\[
 \begin{split}
 D(\mathcal E^h)&=\{f\in L^2(\mathfrak m):hf\in\operatorname{Ran}K^{1/2}\},\\
 \mathcal E^h(f,g)&=\langle K^{-1/2}(hf),K^{-1/2}(hg)\rangle
 \end{split}
 \tag{TDC2}
\]
is densely defined, closed and Dirichlet. Thus all real normal contractions decrease its energy. In particular \(1\in D(\mathcal E^h)\) and \(\mathcal E^h(1,1)=1-p_0\). No condition \(\delta_R\to0\) is used. This theorem permits killing and does not assert conservativity.

The inverse in TDC2 is a form-domain operation, not an assertion that \(K^{-1}h\) exists as an \(L^2(dx)\) vector. Likewise the bulk potential \(b\) will be used in the extended energy space, not assumed to lie in \(L^2(\mathbb R^3,dx)\).

## 2. The actual radial spectrum is Stieltjes

Use the Fourier convention \(\widehat u(k)=\int e^{-ik\cdot x}u(x)\,dx\). PFI, applying the actual hypotheses of the base unit's arbitrary-tangent theorem, gives
\(\kappa(x)=\int e^{ik\cdot x}F(k)\,dk\).
The spectrum is fully absolutely continuous, nonzero and radial, analytic off zero, and \(F(k)\to0\) as \(|k|\to\infty\). Radiality is the explicit conclusion of that base theorem, proved there by two holomorphic mirror charts, the \(o(M^2)\) Laurent bound and cubic cancellation; it is not inferred here from finite geometric symmetry alone. PFI only needed a weaker density consequence but verified every hypothesis of the full theorem. The same base proof, not just its title, gives a positive Stieltjes representation along almost every normal fiber and extends its analytic continuation to the axis.

For clarity, an actual axis representation follows without assuming finite normal fibers in that theorem. For good transverse momenta \(p_n\to0\), its equation (24) has the form
\[
 F(\sqrt t,p_n)=\int_{[0,\infty)}
              \frac{1+\lambda}{t+\lambda}\,\zeta_n(d\lambda),
 \qquad
 \zeta_n([0,\infty))=F(1,p_n).
 \tag{TDC3}
\]
The original measures live on positive \(\lambda\); allowing zero in this notation does not add mass. Continuity bounds their total masses. Pass to a weak subsequential limit on the compactification \([0,\infty]\). For each \(t>0\), the displayed kernel is continuous on that compactification with value one at infinity. Continuity of \(F\) away from zero identifies the limit as \(f(t):=F(\sqrt t,0)\). An atom at infinity would give a nonnegative constant term in \(f\), but \(f(t)\to0\) removes it. The remaining measure, multiplied by \(1+\lambda\), yields
\[
 F(k)=f(|k|^2),\qquad
 f(t)=\int_{[0,\infty)}\frac{\rho(d\lambda)}{t+\lambda},
 \qquad
 0<\int\frac{\rho(d\lambda)}{1+\lambda}<\infty .
 \tag{TDC4}
\]
An atom at zero is allowed and has not been discarded. No homogeneity, selected exponent, or pure Riesz ansatz enters this argument.

The classical reciprocal theorem for Stieltjes functions implies that
\[
 \Psi(t)=\frac1{(2\pi)^3f(t)}
 =c_0+c_1t+\int_{(0,\infty)}(1-e^{-rt})\,\eta(dr),
 \qquad
 c_0,c_1\ge0,\quad\int(1\wedge r)\eta(dr)<\infty .
 \tag{TDC5}
\]
In fact \(\Psi\) is a complete Bernstein function; the displayed Bernstein representation is all the bulk form construction below needs. The factor \((2\pi)^3\) is necessary because the convolution operator with kernel \(\kappa\) has multiplier \((2\pi)^3F\). The classical source and exact scope read are recorded in Section 8; no priority claim for this reciprocal theorem is made.

## 3. Bulk Dirichlet form and its extended positive source

Let \(A_B\) be the nonnegative self-adjoint multiplier \(\Psi(|k|^2)\). Its form on Lebesgue \(L^2(\mathbb R^3)\) is
\[
 \mathcal E_B(u,u)=(2\pi)^{-3}\int
           \Psi(|k|^2)|\widehat u(k)|^2\,dk
       =(2\pi)^{-6}\int\frac{|\widehat u(k)|^2}{F(k)}\,dk .
 \tag{TDC6}
\]
The domain consists of the \(L^2\) functions with finite displayed energy. Closedness and density follow from the multiplier description. The heat kernel \(p_r(x)=(4\pi r)^{-3/2}e^{-|x|^2/(4r)}\), Plancherel and TDC5 give
\[
 \mathcal E_B(u,u)=
 c_0\|u\|_2^2+c_1\|\nabla u\|_2^2+
 \frac12\int\eta(dr)\iint
       p_r(x-y)|u(x)-u(y)|^2\,dx\,dy .
 \tag{TDC7}
\]
Initially apply this to smooth functions; Tonelli and closure extend it. Each term decreases under a real normal contraction. This proves the Dirichlet property directly. The bound \(\Psi(t)\le C(1+t)\) follows from TDC5. Fourier truncation first approximates an arbitrary form-domain function by \(H^1\) functions, and smooth compact approximation in \(H^1\) then converges in this form norm. Consequently \(C_c^\infty\) is a core and the form is regular.

It is irreducible. If the jump measure is nonzero, its heat-kernel mixture is strictly positive at every nonzero displacement, excluding a nontrivial invariant set. If the jump measure is zero, \(c_1>0\) and ordinary Brownian irreducibility applies. The remaining possibility of a constant \(\Psi\) is excluded by \(F(k)\to0\). A possible killing constant does not change this argument.

The zero-resolvent of this form is convolution with \(\kappa\). Indeed the resolvent multiplier \((\Psi+\varepsilon)^{-1}\) increases to \((2\pi)^3F\), the Fourier multiplier of that convolution. Positivity of the semigroup identifies the corresponding positive potential kernels, and the distributional limit is the actual locally integrable kernel \(\kappa\), with no extra contact term.

Write \(W=\widehat w=(2\pi)^{3/2}e^{-|k|^2/2}\). By the original covariance pairing, \(v=\int|W|^2F\). Fourier Cauchy–Schwarz and the Dirichlet contraction \(u\mapsto|u|\) show
\[
 \int_{\mathbb R^3}|u|w\,dx
      \le\sqrt v\,\mathcal E_B(u,u)^{1/2}
      \qquad(u\in D(\mathcal E_B)).
 \tag{TDC8}
\]
Since \(w\) is strictly positive and integrable, this is the usual transience criterion and embeds the energy completion in \(L^1(w\,dx)\). In particular the extended space \(D_{B,e}\) is a Hilbert space for the energy norm, with its usual quasi-continuous representatives.

The original positive bulk potential satisfies
\[
 b=\kappa*w\in D_{B,e},\qquad
 \mathcal E_B(b,b)=v,\qquad
 \mathcal E_B(b,u)=\int w u\,dx\quad(u\in D_{B,e}).
 \tag{TDC9}
\]
One direct verification uses \(b_\varepsilon=(A_B+\varepsilon)^{-1}w\). The multipliers \(\widehat b_\varepsilon=W/(\Psi+\varepsilon)\) converge in the energy norm by domination with \(|W|^2/\Psi\), whose normalized integral is \(v\). Their positive potential limit is the actual \(b\). The last equality follows first on the form domain and then by TDC8. These statements do not require \(b\in L^2(dx)\); the allowed \(1/|x|\) far tail would not itself imply that integrability.

## 4. A genuine Gaussian-weighted plane trace

Place the finite positive Radon measure
\[
 \mu(dy)=\frac{a(y)}{\theta}\,dy
 \quad\text{on }P=\{0\}\times\mathbb R^2 .
 \tag{TDC10}
\]
Its bulk self-energy is finite:
\[
 I_B(\mu):=\iint\kappa_P(x-y)\,\mu(dx)\mu(dy)
    =\theta^{-2}\int_{\mathbb R^2}
                  |\widehat a(p)|^2m(p)\,dp<\infty,
 \qquad m(p)=\int F(q,p)\,dq .
 \tag{TDC11}
\]
This can be seen directly from NKO's integrable plane singularity \(r^{-3/2}\) in two dimensions and the Gaussian density, with the far bound controlling infinity. PFI already justified the true spectral trace \(m\); it is not a formal restriction of a distribution. Fourier Cauchy–Schwarz gives \(\int|u|\,d\mu\le I_B(\mu)^{1/2}\mathcal E_B(u,u)^{1/2}\) on the smooth core; the absolute-value version uses the Dirichlet contraction and approximation. Capacity test functions therefore show that \(\mu\) charges no polar set. It is a finite-energy smooth measure, and the inequality extends to quasi-continuous representatives in the extended space. Thus the trace theorem applies without presupposing a trace for nonsmooth functions.

The distinction between supports is retained. The topological support of \(\mu\) is all of \(P\). Its quasi-support \(F_\mu\) is the set used by the trace theorem; we need not assert that every point of \(P\setminus F_\mu\) is polar. The trace form has a regular realization on the topological support, with the same \(L^2(\mu)\) space. This is enough for every identity below and avoids making an unsupported full quasi-support claim.

Let \(T\) denote quasi-continuous restriction to \(F_\mu\). In the transient extended space, orthogonal projection away from the zero-trace subspace gives the harmonic extension \(H\). The standard trace theorem gives
\[
 \begin{split}
 D(\mathcal E^\mu)&=T(D_{B,e})\cap L^2(\mu),\\
 \mathcal E^\mu(v,z)&=\mathcal E_B(Hv,Hz).
 \end{split}
 \tag{TDC12}
\]
This is a closed Dirichlet form on \(L^2(\mu)\). The extension \(H\) preserves nonnegativity; its hitting representation, or the trace theorem's Markov construction, gives \(Hz\ge0\) when \(z\ge0\). The source read supplies this theorem with precisely the extended-domain and quasi-support formulation used here. No finite collection of observation blocks is substituted for the plane.

We next identify its Green operator explicitly. If \(f\) is bounded with compact plane support, the signed measure \(f\mu\) has finite energy. Its potential
\[
 u_f=\kappa*(f\mu)\in D_{B,e},\qquad
 \mathcal E_B(u_f,u)=\int f\,Tu\,d\mu
 \tag{TDC13}
\]
is defined by the energy Riesz representation, equivalently by Fourier pairing. It is an ordinary bounded continuous function. To check continuity across the plane, the uniform integral of the singularity over a plane disk of radius \(\varepsilon\) is \(O(\varepsilon^{1/2})\), even if the evaluation point is a small normal distance off that disk. Off this disk, continuity follows by dominated convergence. Compact support and the far bound treat infinity. Hence its quasi-continuous trace is the actual plane integral.

The right side of TDC13 vanishes on every zero-trace extended function, so \(u_f=H(Tu_f)\). Therefore
\[
 \begin{split}
 \mathcal E^\mu(Tu_f,z)&=\int fz\,d\mu,\\
 Tu_f(x)&=\int\kappa_P(x-y)f(y)\,\mu(dy)=:G^\mu f(x).
 \end{split}
 \tag{TDC14}
\]
This proves the Green restriction identity rather than importing it without matching its measure.

Define the unitary map
\[
 U:L^2(\mu)\longrightarrow L^2(dx),\qquad
 Uf=\frac{s f}{\sqrt\theta}.
 \qquad UG^\mu U^{-1}=K .
 \tag{TDC15}
\]
Direct multiplication verifies the last equality. Since \(K\) is bounded, \(G^\mu\) is bounded. The dense compact test class in TDC14 lies in the generator domain and satisfies \(A_\mu G^\mu f=f\). Closedness of the generator extends this identity to every \(f\in L^2(\mu)\). Its kernel is zero: if \(A_\mu z=0\), pairing against \(G^\mu f\) for dense \(f\) gives \(\langle f,z\rangle=0\). Thus
\[
 A_\mu^{-1}=G^\mu,\qquad
 UA_\mu U^{-1}=K^{-1},\qquad
 D(\mathcal E^\mu)=U^{-1}\operatorname{Ran}K^{1/2}.
 \tag{TDC16}
\]
These are spectral operator/form identities. They also show \(A_\mu\ge I\), because \(\|K\|=1\). They do not put the source in the operator domain.

## 5. The source condition is paid by the positive bulk source

The actual continuous \(b\) has trace \(b_P\). By TDC9 and orthogonal harmonic projection,
\[
 b_P\in D(\mathcal E^\mu),\qquad
 \mathcal E^\mu(b_P,b_P)\le v,\qquad
 0<b_P\le1 .
 \tag{TDC17}
\]
The ordinary \(L^2(\mu)\) condition holds because \(\mu\) is finite and \(b_P\) bounded. For any nonnegative \(z\in D(\mathcal E^\mu)\),
\[
 \mathcal E^\mu(b_P,z)
   =\mathcal E_B(Hb_P,Hz)
   =\mathcal E_B(b,Hz)
   =\int w\,Hz\,dx\ge0 .
 \tag{TDC18}
\]
The second equality is orthogonality to the zero-trace subspace; the third is TDC9; positivity is that of \(H\) and the original \(w\). This is the effective source positivity that would not follow merely from a nonnegative scalar Fourier quotient.

For completeness, TDC18 implies the required semigroup excessivity inside the ordinary trace form domain. For \(\alpha>0\), let \(r_\alpha=b_P-\alpha(A_\mu+\alpha)^{-1}b_P\). Then
\(\mathcal E^\mu_\alpha(r_\alpha,z)=\mathcal E^\mu(b_P,z)\ge0\) for nonnegative \(z\). Test with \(z=r_\alpha^-\). The Dirichlet positive/negative-part inequality gives
\(0\le\mathcal E^\mu_\alpha(r_\alpha,r_\alpha^-)
\le-\mathcal E^\mu_\alpha(r_\alpha^-,r_\alpha^-)\);
hence \(r_\alpha^-=0\). The positive resolvent approximation to the semigroup now yields
\[
 \alpha(A_\mu+\alpha)^{-1}b_P\le b_P,\qquad
 e^{-tA_\mu}b_P\le b_P\quad(t\ge0).
 \tag{TDC19}
\]
For the second assertion iterate the first with \(\alpha=n/t\) and use the strong Euler limit. No expression \(A_\mu b_P\) as an \(L^2\) vector is needed.

## 6. The exact source transform and its Dirichlet property

Set \(g=b_P/\sqrt v\). It is strictly positive, belongs to \(D(\mathcal E^\mu)\), and is excessive by TDC19. Multiplication by \(g\) is unitary from \(L^2(g^2\mu)\) to \(L^2(\mu)\). Define
\[
 \begin{split}
 D(\mathcal E^{\mu,g})&=\{f\in L^2(g^2\mu):gf\in D(\mathcal E^\mu)\},\\
 \mathcal E^{\mu,g}(f,z)&=\mathcal E^\mu(gf,gz),\\
 \mathcal T_t^g f&=g^{-1}e^{-tA_\mu}(gf).
 \end{split}
 \tag{TDC20}
\]
Unitary transport makes this densely defined and closed. If \(0\le f\le1\), positivity and excessivity give \(0\le e^{-tA_\mu}(gf)\le e^{-tA_\mu}g\le g\). Thus the transported semigroup is sub-Markov and the form is Dirichlet. This also proves the normal contraction property through the standard closed-form/semigroup equivalence. The conventional excessive-function transform theorem gives the same conclusion; the direct calculation shows exactly which hypothesis pays it.

The weights coincide with the original natural-plane source:
\[
 Ug=h,\qquad g^2\mu=h^2dx,\qquad
 \mathcal E^{\mu,g}(f,z)
 =\langle K^{-1/2}(hf),K^{-1/2}(hz)\rangle .
 \tag{TDC21}
\]
TDC16 gives the domain equality in TDC2. This proves the theorem on the full actual physical plane \(L^2(h^2dx)\), with no leftover covariance range projection because PFI paid injectivity. Also
\[
 \mathcal E^h(1,1)=v^{-1}\mathcal E^\mu(b_P,b_P)
      =\|K^{-1/2}h\|^2=1-p_0\in(0,1).
 \tag{TDC22}
\]
This is an energy identity, not yet a claimed construction of an occupation initial measure.

## 7. Plane Stieltjes structure is compatible with nonlocality

The same spectral input gives a useful explicit check. Tonelli in TDC4 yields, for \(t=|p|^2>0\),
\[
 m(p)=M(t),\qquad
 M(t)=\pi\int_{[0,\infty)}\frac{\rho(d\lambda)}{\sqrt{t+\lambda}} .
 \tag{TDC23}
\]
PFI proves finiteness almost everywhere. If this integral is finite at one \(t_0>0\), comparison of the denominators proves finiteness at every \(t>0\). In particular \(M(t)\le M(1)t^{-1/2}\) for \(0<t\le1\), and \(M(t)\le M(1)\) for \(t\ge1\).

The elementary identity
\[
 (t+\lambda)^{-1/2}
   =\frac1\pi\int_\lambda^\infty
                \frac{dr}{(t+r)\sqrt{r-\lambda}}
 \tag{TDC24}
\]
shows that \(M\) is Stieltjes. Thus the ordinary unweighted plane convolution Green operator has the complete Bernstein inverse multiplier
\(\Psi_P(t)=1/[(2\pi)^2M(t)]\).
This is a Markov potential, not a local Gaussian-field Markov assertion.

In fact this plane multiplier need not, and here does not, acquire a Brownian diffusion term. The measure \(\rho\) has positive finite mass on some compact interval, giving \(M(t)\ge c(t+C)^{-1/2}\) for large \(t\). Consequently \(\Psi_P(t)/t\to0\), so its Bernstein diffusion coefficient is zero. On the other hand \(M(t)\to0\) by dominated convergence against its integrable \(t=1\) kernel, and hence \(\Psi_P\) is unbounded and has a nonzero jump part. Its heat-kernel mixture is nonlocal. Even the pure Coulomb bulk case has a plane inverse proportional to \(|p|\). The weighted source transform does not justify replacing this by a local Laplacian.

## 8. Sources, roles and scope

The argument combines existing classical form theory with the actual kernel and source identifications, rather than claiming a new reciprocal, trace or Doob-transform theorem. The mathematical input actually used is as follows.

| Source | Actual identity and read scope |
| --- | --- |
| NKO author raw | 289a30a9b01987abd15db3f4216cf16065d5cbc7; 34,687 B /373 literal LF; SHA-256 bcb636849fb395d3489efc8fc4e0c82a453946c44a49a322d6b4799a6bb2dfac. This writer coauthored and fully read it; whole source was freshly refetched at 20:44:16 UTC and all hashes/counts checked at 20:46:27 UTC. Used only its actual SQ compactness objects, plane bounds, Gaussian source and common-space operator. |
| PFI author raw | f6a5303a38dec13fedaa13ddea55e4480bb61629; 22,221 B /215 literal LF; SHA-256 9ef81be00c5bd00cd6bc591504717f6046a3e55473fd98dec53f33a0345e7b46. All 215 lines previously read by this writer, completed 20:19:15 UTC, and whole exact object reverified at the same 20:44:16/20:46:27 recovery. Used its actual kernel hypotheses, full spectrum and true plane trace, injectivity and source energy. Its later canonical/publication events remain separately recorded. |
| Base unit arbitrary-tangent covariance | 53757ae206642fb533d3b0ee236620401de78e3e; 26,662 B /603 literal LF; SHA-256 3e6d303f53203e0d7bcb6459ded38eb90615a5cb72b808b7fac0d28f95816eb0. Whole actual fetch/hash at 20:52:57 UTC; freshly read selected complete ranges 1–55, 289–376 and 469–487 at 20:54:19 UTC; the full intervening 377–487 mirror-continuation and Laurent-cancellation argument was additionally read at 21:15:00 UTC. These give the theorem's precise assumptions/conclusion, Stieltjes measures and exceptional-fiber extension, and the explicit full radial conclusion. PFI had already paid its application to the actual NKO kernel. This is not a claimed new full 603-line review. |

The primary classical reciprocal input was checked in Alexander Gomilko, Markus Haase and Yuri Tomilov, [*Bernstein functions and rates in mean ergodic theorems for operator semigroups*, arXiv:1112.0286v1](https://arxiv.org/pdf/1112.0286): the Stieltjes definition (2.13), complete statements of Theorems 2.10 and 2.11, and the Bernstein representation (2.7) and coefficient limits in the surrounding definitions. The paper itself credits the classical reciprocal theorem to Schilling–Song–Vondraček, Proposition 7.1 and Theorem 7.3. The original book was not fully read in this task. The actual selected text reads covered extracted lines 381–423, 726–742 and 838–856, with the final representation check completed at 21:10:55 UTC. The bulk Dirichlet and core verifications in Section 3 are spelled out here from the displayed Bernstein representation.

The primary trace formulation was checked directly in Liping Li, [*Generalizing Dirichlet-to-Neumann Operators*, arXiv:2202.10914v1](https://arxiv.org/pdf/2202.10914): Section 2.1's setup, Lemma 2.1 and its proof, Remark 2.2, formula (2.3), Theorem 2.4 and its proof; and Section 3.4's excessive-function definition, transformed form/semigroup formulas and Corollary 3.13 with its proof. The selected actual text ranges are 223–374, 1491–1509 and 1521–1637 (the excessive-function definition and stated transform portions), with the remaining setup/representation gaps checked by 21:10:55 UTC. The adopted case is the unperturbed nonnegative form. In particular the source explicitly distinguishes quasi-support from topological support and gives a regular realization on the latter. The present application separately proves finite energy of the Gaussian plane measure, identifies its actual Green kernel, and pays source excessivity. PDF screenshot requests returned only image placeholders through the available tool; no visual page reading is claimed. The actual selected text readings supply the cited statements.

The old unpublished trace draft is not an input. The new branch hpc_author_sanity supplied author-side checks of the trace-domain argument and the ordinary \(L^2(\mu)\) source transform, not an independent mathematical review. This writer and root contributed the explicit weighted-plane unitary and the original-source identification. A separate complete nonauthor review is needed before this manuscript is treated as reviewed research.

The conclusion is deliberately limited: the same inverse form singled out by ICM is Dirichlet for each actual NKO/PFI covariance kernel even without defect collapse. Thus that necessary form condition by itself creates no contradiction. No assertion is made here that the original finite-lattice Ising inverse covariance has the Markov property, that a compressed block Gram matrix is a true spatial potential kernel, or that a Markov potential implies spatial locality of a Gaussian field.

The original Gaussian, its prescribed normalization and the inherited SQ kernel subsequence are retained. Uniqueness of that kernel, an all-real-mesh field limit, non-Gaussianity, the nonlinear CP posterior approximation and full conformal covariance remain separate unpaid parts of the original problem. A finite killing-density and common occupation-law construction, although suggested by TDC18 and TDC22, must verify its measure representation, total mass and finite lifetime occupation before being stated as a theorem; it has not been substituted for those remaining Ising requirements here. This final paragraph preserves the scope of the frozen author draft. The separate author-freeze record is 2026-10-08 21:15:18 UTC; that timestamp was recorded as metadata and was not present in this raw paragraph. The exact raw was subsequently saved as be35788a89b1c01255df3f1301bcb635a748208e and fully read back at 2026-10-08 21:16:27 UTC. Its separately actual complete raw-review prefix is b009764660effef69a8b1a0a65e585e55c6826a9, 34396 B /228 literal LF, SHA-256 a9bfcb4edf5502256b24c19e35153526619cd33506b06bafec0f727ea5bacfef, read back at 2026-10-08 21:43:26 UTC. Canonical binding and repository path/tree/commit/ref publication are distinct later operations. No later theorem is inserted as a premise of the frozen proof.
