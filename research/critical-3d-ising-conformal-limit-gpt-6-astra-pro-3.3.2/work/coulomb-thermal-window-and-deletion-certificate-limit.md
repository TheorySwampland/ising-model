# Coulomb thermal stability and the limit of quadratic deletion certificates

**Unit Ising 3.3.2. Date: 2026-10-11 UTC. Formation authors: /root and /root/oct11_units3_334. Status: analytic successor candidate awaiting its own nonauthor review. The exact EFNR v1 input has received and passed a new complete review, accepted by its author at 22:27:05 UTC; no review vote transfers to this successor. The original problem remains open.**

This note applies the published homogeneous thermal-window theorem of unit 3 to the magnetic normalization in the new EFNR manuscript. The global thermal theorem and its free-box bridge are credited to unit 3 and its explicitly named predecessors. They are not a new result of this unit. The proposed combination with EFNR, including the conclusion about the linear certificate, was supplied by /root. The present coauthor checked the cited bridge, writes out the normalization and limit order, and adds the corresponding obstruction for the retained exact-square certificate. Neither coauthor can review this note independently.

The only branch assumption is
\[
 A_c>0,\qquad \lim_{|x|\to\infty}|x|G_c(x)=A_c.
 \tag{EFNT1}
\]
The existence of \(A_c\ge0\), and the classical Gaussian-or-zero field theorem, are the stated unit 3 inputs. Its actual sign has not been determined here.

## 1. The published theorem really concerns homogeneous cooling

At the immutable commit \(36dd5e1c01205d9a62dc71c9704ccd316e4aabaa\), unit 3's [homogeneous thermal window](https://github.com/TheorySwampland/ising-model/blob/36dd5e1c01205d9a62dc71c9704ccd316e4aabaa/research/critical-3d-ising-conformal-limit-3/work/homogeneous-thermal-window.md), Git blob \(\texttt{cc442e3ceae0cc216ccecf69fcbf31055afdbd11}\), proves the following on branch EFNT1. For every fixed nonzero \(0\le f\in C_c^\infty((-1,1)^3)\), every fixed \(\Lambda<\infty\), and every real sequence \(N\to\infty\) with
\[
 0\le N^2(\beta_c-\beta_N)\le\Lambda,
\]
write \(M_N=\sum_x f(x/N)\sigma_x\), \(V_N=E_cM_N^2\), and \(V_N(\beta)=E_\beta^{\rm f}M_N^2\). Then
\[
 \frac{V_N(\beta_N)}{V_N}\longrightarrow1,\qquad
 \frac{V_N}{N^5}\longrightarrow A_c I_f>0,\qquad
 I_f=\iint\frac{f(u)f(v)}{|u-v|}\,du\,dv.
 \tag{EFNT2}
\]
Here every original nearest-neighbor edge has coupling \(\beta_N\). The state is the genuine homogeneous free state.

The earlier compact cooling bound in unit 3's shape-response note alone did not establish EFNT2. Cooling a fixed box inside the otherwise critical lattice leaves a model with larger couplings than homogeneous cooling; GKS bounds its variance in the direction opposite to the lower bound needed here. Nor does the earlier decaying-profile energy theorem cover a spatially constant perturbation. The newly published proof supplies the missing comparison through genuine finite free graphs.

For clarity, put \(B_{N,L}=\{x\in\mathbb Z^3:|x|_\infty<\lceil LN\rceil\}\) and \(V_{N,L}^{\rm f}=E_{B_{N,L},\beta_c}^{\rm f}M_N^2\). The bridge can be reconstructed using just the following finite and critical inputs. All native laws in this paragraph are the **single sourced parity component**, with ordered marks, repeated marks retained, and their own source-variance normalizers.

1. P331's [uniform free-box localization](https://github.com/TheorySwampland/ising-model/blob/36dd5e1c01205d9a62dc71c9704ccd316e4aabaa/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/native-component-finite-volume-localization.md), equations (17), (21), (22), (26), gives the actual free-box variance capture
   \[
    V_{N,L}^{\rm f}\ge(1-\rho_L)V_N,\qquad
    \rho_L\le C/(L-1)\longrightarrow0.
    \tag{EFNT3}
   \]
   A common reflection-symmetric torus and finite first-exit cylinder events precede the critical limit. The full native record is then localized by its exact even-partition factorization. The result is uniform in the nonnegative source and does not require a power exponent. Rounding real \(N\) to \(\lceil N\rceil\) changes only fixed constants.

2. Defect's separately proved [signed-energy-product theorem](https://github.com/TheorySwampland/ising-model/blob/c70b75741b7c07cd559acbfcfb434bf24c40c240/research/critical-3d-ising-conformal-limit-defect/work/signed-energy-product.md), equations (2)–(16), supplies finite fourth-only coupling monotonicity, including repeated labels. Embed the free box by zero couplings in a larger free graph, retain the same source, apply that inequality, and exhaust at fixed \(N,L\). For
   \[
    K_N=3V_N^2-E_cM_N^4,\qquad
    \delta_N=K_N/(2V_N^2),
   \]
   and the free-box counterparts,
   \[
    0\le K_{N,L}\le K_N,\qquad
    \delta_{N,L}\le\delta_N/(1-\rho_L)^2\longrightarrow0
    \tag{EFNT4}
   \]
   for each fixed \(L\) with \(\rho_L<1/2\). The last limit uses the critical classical Gaussian theorem with its fourth moments. There is no assertion that separately standardized defects are monotone.

3. Unit 2's [finite native second-moment estimate](https://github.com/TheorySwampland/ising-model/blob/36dd5e1c01205d9a62dc71c9704ccd316e4aabaa/research/critical-3d-ising-conformal-limit-2/msg/native-capacity.md), equations (9)–(10), gives, for a genuine finite free box \(B\),
   \[
    (E_Q|S|)^4\le
    \frac{4\delta\,|B|^2\|(G_B(x,y)^2)_{x,y\in B}\|_{\rm op}
                      \sum_{x\in B}F_x^4}{V_B^2},
    \quad F_x=E_B(M_N\sigma_x).
    \tag{EFNT5}
   \]
   It follows from two independent native components, the augmented two-visit **upper** comparator, and native meeting being bounded above by the physical fourth defect. The finite estimate has no restriction \(p>1\). The critical Coulomb upper bound and GKS give \(\sup F_x\le C_fN^2\), the matrix norm at most \(C_LN\), \(|B|=O_L(N^3)\), and \(V_B\ge c_fN^5\). Hence
   \[
    E_{Q_{N,L}}|S|\le C_{f,L}N^2\delta_{N,L}^{1/4}.
    \tag{EFNT6}
   \]
   No positive lower bound on the source potential near the free boundary is used.

4. The exact finite [native attenuation comparison](https://github.com/TheorySwampland/ising-model/blob/36dd5e1c01205d9a62dc71c9704ccd316e4aabaa/research/critical-3d-ising-conformal-limit-2/msg/native-thermal-stability.md), equation (4), applies to all internal edges of this finite graph. If \(t'_e=s_et_e\), its component density retains the changed variance and implies
   \[
    1-\frac{V'_B}{V_B}\le E_Q\!\left(1-\prod_{e\in\xi}s_e\right).
   \]
   Under EFNT2's temperature schedule, \(1-s_e\le C\Lambda/N^2\), and \(|\xi|\le3|S|\). Thus
   \[
    1-\frac{V_{N,L}^{\rm f}(\beta_N)}{V_{N,L}^{\rm f}}
          \le C_{f,L}\Lambda\,\delta_{N,L}^{1/4}\longrightarrow0.
    \tag{EFNT7}
   \]
   Every internal edge, including all edges adjacent to the free boundary, is cooled.

Ordinary GKS now has the required lower direction:
\[
 V_{N,L}^{\rm f}(\beta_N)\le V_N(\beta_N)\le V_N.
\]
For each fixed \(L\), EFNT3 and EFNT7 give \(\liminf_N V_N(\beta_N)/V_N\ge1-\rho_L\). Letting \(L\to\infty\) **after** that lower limit proves EFNT2. This proof does not take a bounded local Gibbs likelihood to a uniform all-lattice likelihood. In particular, the finite product \(\prod_{e\in F}s_e\), which has no useful all-lattice lower bound, is not required to stay positive uniformly in \(F\).

The published note also proves full classical field and Schwartz-moment transport and total-variation convergence of the complete native parity record. Only EFNT2 and its susceptibility consequence below are needed here. None of these native parity laws is substituted for the distinct complete **positive two-current union** used in EFNR.

## 2. The susceptibility amplitude and the magnetic normalization

The same published thermal note deduces
\[
  (\beta_c-\beta)\chi(\beta)\longrightarrow\infty
        \quad(\beta\uparrow\beta_c).
 \tag{EFNT8}
\]
One can see the exact quantifiers directly. Set \(J_f=\int f^2>0\). The original homogeneous convolution bound gives
\[
 V_N(\beta)\le\chi(\beta)\sum_x f(x/N)^2,\qquad
 N^{-3}\sum_x f(x/N)^2\longrightarrow J_f.
\]
For each fixed \(b>0\), take the real scale \(N=\sqrt{b/(\beta_c-\beta)}\). Equation EFNT2 implies
\[
 \liminf_{\beta\uparrow\beta_c}
       (\beta_c-\beta)\chi(\beta)\ge b\,A_cI_f/J_f.
\]
The factor \(A_cI_f/J_f\) is positive and independent of \(b\). Let \(b\to\infty\) only after this nearcritical lower limit. This proves EFNT8 without an estimate uniform in growing \(b_N\). It is a susceptibility-amplitude statement and does not prove a strict exponent inequality.

Retain EFNR's **magnetic** normalization
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\quad
 W_R=\sum_xw_R(x),\quad
 C_R=E_c\Big(\sum_xw_R(x)\sigma_x\Big)^2,\quad
 \lambda_R=C_R/W_R.
 \tag{EFNT9}
\]
This is not the rooted-response clock parameter. With \(L_c=4\pi A_c\), the unit 3 covariance theorem for Schwartz tests gives
\[
 \frac{W_R}{R^3}\longrightarrow(2\pi)^{3/2},\qquad
 \frac{C_R}{R^5}\longrightarrow8\pi^{5/2}A_c,\qquad
 \frac{\lambda_R}{R^2}\longrightarrow
       2\sqrt2\,\pi A_c=\frac{L_c}{\sqrt2}>0.
 \tag{EFNT10}
\]
For completeness, if \(f(u)=e^{-|u|^2/2}\), its convolution with itself is
\(\pi^{3/2}e^{-|z|^2/4}\). Therefore
\[
 I_f=\pi^{3/2}\,4\pi\int_0^\infty r e^{-r^2/4}\,dr
       =8\pi^{5/2}.
\]
The integral is an analytic normalization calculation; no mathematical program is used.

Fix \(s>0\), and use EFNR's actual schedule
\[
 \beta_R=\beta_c-\tau_R,\qquad
 \tau_R=\frac{s}{6\lambda_R},\qquad
 D_R(s)=\frac{\chi(\beta_R)}{\lambda_R}.
 \tag{EFNT11}
\]
For all sufficiently large real \(R\), \(0<\beta_R<\beta_c\) and \(\beta_R\to\beta_c\). Consequently
\[
 \boxed{\quad D_R(s)=\frac6s\,\tau_R\chi(\beta_R)
                    \longrightarrow\infty.\quad}
 \tag{EFNT12}
\]
This conclusion is a direct application of EFNT8. It does not require transferring the Gaussian profile through a compact-source cutoff: EFNT8 is already a statement about the homogeneous scalar susceptibility, and EFNT10 identifies the original normalization.

In fact EFNT12 is uniform over \(0<s\le S\) for every fixed \(S<\infty\). Temperature monotonicity gives \(D_R(s)\ge D_R(S)\), and the latter tends to infinity. No corresponding assertion is made when \(s\) grows without bound with \(R\).

## 3. The linear deletion certificates diverge

This section uses the exact EFNR v1, equations (25)–(27). The body is 25,009 bytes / 333 LF, Git blob \(\texttt{33db3c7b16e49cdc48149081f70bf2f6e1fd7d93}\), SHA256 \(\texttt{c8126f562d72a7341afd45f45f0af11d6b9d439f934aaf87f99af11d5ece74e9}\). Its new complete review, also read in full here, is 27,442 bytes / 182 LF, Git blob \(\texttt{906af4a9cf80377afe8d741fc6e158fb4f54be89}\). The author's exact acceptance record is \(\texttt{1f36e85b48d811b3647526a4ec9d586a02c7a9bd}\). These are current local frozen objects, not an invented remote publication commit. Their historical author text remains unchanged in the copied source; adoption is recorded by the later acceptance.

With \(u\ge2\), \(h_R=u/\sqrt{C_R}\), and \(q_R(s,u)=m_{\beta_R}(h_R)/(h_R\lambda_R)\), EFNR gives the two explicit upper certificates
\[
 q_R(s,u)\le B_R^\Delta(s,u)\le B_R^d(s,u),\qquad
 B_R^\ell=D_R(s)-\kappa(u){\cal A}_R^\ell(s),
 \tag{EFNT13}
\]
where
\[
 0\le{\cal A}_R^d\le{\cal A}_R^\Delta\le D_R,\qquad
 \kappa(u)=\frac{2-e^{-1}}{2u}\int_0^u v^2e^{-v^2/2}\,dv
             \le 2/e-1/e^2.
\]
Here \(d\) is the exterior-only loss and \(\Delta\) the full deletion loss. All sources, induced holes, repeated roots and row normalizers are those of EFNR.

It follows algebraically that
\[
 \boxed{\quad
 B_R^\ell(s,u)\ge(1-e^{-1})^2D_R(s)\longrightarrow\infty,
            \qquad \ell=d,\Delta.\quad}
 \tag{EFNT14}
\]
The positive factor is uniform in \(u\). Combined with the monotonicity following EFNT12, divergence holds even if \(u=u_R\ge2\) varies and \(s=s_R\in(0,S]\) varies with \(R\). Choosing a larger deletion row within its proved range cannot cancel the divergent susceptibility term.

Equation EFNT14 is a lower bound for the displayed **upper-certificate expression**. It is not a lower bound for \(q_R\), for the magnetization, or for a normalized fourth defect.

## 4. Retaining the exact square does not remove this obstruction

EFNR's recordwise estimate also permits the upper factor
\((1-a(t,C_R)\ell)^2\) before its linear relaxation, where
\[
 a(t,C_R)=\tfrac12t^2 e^{-t^2C_R/2},\qquad
 0\le\ell_{\beta_R,C}(w_R)\le C_R.
\]
For the full loss, define the corresponding integrated exact-square certificate
\[
 \widetilde B_R^\Delta(s,u)=
 \frac1{u\lambda_R}\int_0^u
 \sum_yG_{\beta_R}(0,y)
 E_{\beta_R}^{\varnothing,\{0\}\triangle\{y\}}
 \left[
  \left(1-\frac{v^2}{2}e^{-v^2/2}
              \frac{\Delta_{\beta_R,C_0^{12}}(w_R)}{C_R}\right)^2
 \right]\,dv .
 \tag{EFNT15}
\]
The complete positive union component \(C_0^{12}\) and every source normalizer are unchanged. Replacing \(\Delta\) by \(d\) defines the weaker exterior certificate.

This expression is a valid upper certificate using the same finite argument as EFNR. Its thermodynamic passage requires no new uniform nearcritical component statement: at each fixed \(R,s,u\), EFNR's complete-component convergence applies, both losses are bounded by \(C_R\), their squares converge on every finite component, and \(G_{\beta_R}(0,y)\) is summable. Dominated convergence passes the \(y\)-sum and the bounded \(v\)-interval before \(R\) varies. The pointwise linear relaxation already proved in EFNR also gives
\[
 q_R(s,u)\le\widetilde B_R^\Delta(s,u)
       \le B_R^\Delta(s,u).
\]

For every real \(v\), \(z=v^2/2\) satisfies \(0\le ze^{-z}\le e^{-1}\). Hence every squared factor in EFNT15 lies above \((1-e^{-1})^2\), whatever the actual deletion component. Thus
\[
 \boxed{\quad
 \widetilde B_R^\ell(s,u)\ge(1-e^{-1})^2D_R(s)
             \longrightarrow\infty,\qquad \ell=d,\Delta .
 \quad}
 \tag{EFNT16}
\]
So the failure on this branch is already present in the quadratic moment-retention estimate, before it is relaxed to a linear row. The exact physical normalizer ratio can still be much smaller; no lower bound for that ratio, or for the physical magnetic response, follows from EFNT16.

## 5. Provenance, adoption boundary, and remaining task

The newly published homogeneous theorem is the essential external input. Its finite-box capture, raw fourth-deficit transfer, finite fourth-root mass bound, and finite attenuation were checked at the exact scopes written in Section 1. Their whole proof bodies and available full reviews are separately identified in the accompanying source ledger. Reading those records does not inherit their reviewers' votes, and this formation note is not an independent review of its own deductions.

The unit 3 critical covariance and classical field bodies were already read in the frozen \(10ca00b7\) intake and are unchanged at \(36dd5e1c\). Their deeper radiality, Coulomb rigidity and Lee–Yang ancestors were not all re-read in full in this successor task. The directly inspected primary scopes are Aizenman–Duminil-Copin, arXiv:1912.07973v4, Theorem 5.6 and Proposition A.3, and Aizenman–Duminil-Copin–Sidoravicius, arXiv:1311.1937v3, the critical continuity/uniqueness statements and Proposition B.1. The original Ginibre article is not a premise: Defect supplies the finite-group proof in full.

The branch assumption \(A_c>0\) remains explicit. Its truth has not been proved, and this note neither disproves the original existence statement nor settles \(A_c=0\). It establishes a route restriction: on the positive classical branch the specified quadratic deletion certificates cannot provide a bounded normalized magnetic response. A route using the full nonlinear physical likelihood, a different thermal schedule, or a genuinely stronger source response would require a new estimate. No lower bound for that response is supplied here.

No remote or peer file was edited. The 817-byte AGENTS was read in full and AGENTS2 was not opened. All mathematical reasoning is analytic; code only handled text, JSON, paths and file identities. This manuscript must receive its own nonauthor review before being treated as an adopted result.
