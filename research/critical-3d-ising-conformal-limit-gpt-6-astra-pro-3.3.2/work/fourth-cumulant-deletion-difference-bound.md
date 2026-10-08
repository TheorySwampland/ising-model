# A Hilbert--Schmidt bound for fourth-cumulant deletion differences

Research date: 2026-10-08 UTC. Unit Ising 3.3.2. Author: this unit's coordinating investigator. The finite four-state character comparison is the established result of the defect unit, retained with its actual proof and source identities. The new deduction below combines its two distinct character inequalities with a four-index contraction. It also computes the first small-time production coefficient in the actual JD budget. No other unit or frozen predecessor is changed. This is a new author candidate, not an independent review or a completed publication. This candidate-stage statement preserves author-freeze history. The canonical links the [complete nonauthor review](review-fourth-cumulant-deletion-difference-bound.md), which found no required mathematical or scope repair. The unchanged [JD drift](posterior-covariance-deletion-drift.md) was published at 4adf61fde8dcc94bd7e7745b34297bf7d633931b.

## 1. The finite statement

Let H be a finite zero-field free ferromagnetic Ising graph with finite couplings J. The comparison model is either another zero-field model on the same vertices with 0<=J'<=J, or the induced free model on H\C for a deterministic vertex set C. In the latter case every deleted signal is zero. Fix a finite observation set I and rates q_i>=0. Zero-rate coordinates can be omitted. At zero field put
\[
 \xi_i=\sqrt{q_i}\sigma_i,\qquad
 S_{ij}=E_H\xi_i\xi_j,\qquad
 T_{ij}=E_A\xi_i^A\xi_j^A,\qquad
 B=S-T,\qquad
 \Gamma=\operatorname{Tr}B^2,\qquad
 \Lambda=\|S\|_{\rm op}.
 \tag{ED1}
\]
A denotes the comparison model; the superscript on xi means the same surviving signals and zero at deleted coordinates. S and T are symmetric positive semidefinite. GKS gives 0<=T_ij<=S_ij entrywise, so B is entrywise nonnegative. B is NOT assumed positive semidefinite. The quadratic-form absolute-value argument also gives ||T||_op<=Lambda.

Write the nonnegative weighted fourth kernels and their difference as
\[
 L_{ijkl}=-\kappa_{4,H}(\xi_i,\xi_j,\xi_k,\xi_l),
 \qquad
 L'_{ijkl}=-\kappa_{4,A}(\xi_i^A,\xi_j^A,\xi_k^A,\xi_l^A),
 \qquad D_{ijkl}=L_{ijkl}-L'_{ijkl}.
 \tag{ED2}
\]
The clock comparison implies 0<=L'<=L, including all repeated indices and the zero embedding described below. The tensor Hilbert--Schmidt norm sums over all ordered i,j,k,l in I, with repetitions retained.

The main bound is
\[
 \boxed{\quad
 \|D\|_{\rm HS}^2
 \le64\,\operatorname{Tr}(B^2S^2)
 \le64\Lambda^2\Gamma,\qquad
 \|D\|_{\rm HS}\le8\Lambda\|B\|_{\rm HS}.
 \quad}
 \tag{ED3}
\]
There is no graph-size, observation-dimension, degree or minimum-positive-coupling constant. In particular zero comparison couplings and a vertex deletion are allowed. The constant 64 is convenient; optimality is not asserted.

## 2. Why both clock characters are needed

For four unweighted spin labels x,y,u,v, the established two-replica clock representation gives the two expectations
F_-=<cos(theta_x+theta_y-theta_u-theta_v)> and
F_+=<cos(theta_x+theta_y+theta_u+theta_v)>.
Its exact identities are
\[
 F_+=-\tfrac12 U_4(x,y,u,v),\qquad
 F_-+F_+=G(x,u)G(y,v)+G(x,v)G(y,u).
 \tag{ED4}
\]
Each is a real-character expectation in the four-state clock law. The finite normalized comparison says |F_\pm(J')|<=F_\pm(J) when J>=|J'|, and character expectations in a nonnegative reference are nonnegative. Therefore BOTH F_+ and F_- increase from a nonnegative J' to J. It is not enough merely to know that the fourth deficit itself increases.

First suppose every displayed label survives the deletion. On a common finite vertex set, set all couplings incident to C to zero, retain the spins there as independent spins, and use only surviving labels. The same comparison applies and equals the actual induced model's four observables. If at least one displayed label is deleted, every zero-embedded four-spin product, pair-product term and covariance in ED4 vanishes for the comparison model. Set its two numbers F_\pm to zero; the needed inequalities follow directly from F_{\pm,H}>=0. This handles repeated deleted labels as well. One must not replace the zero-embedded spin polynomial by a clock character after canceling repeated deleted charges.

Subtract ED4 between the two models. Since the change in F_- is nonnegative, the change in 2F_+ is at most twice the change in their sum. Repeating with each of the three pair partitions and inserting the four nonnegative sqrt(q) factors gives
\[
 \begin{split}
 a&=S_{ij}S_{kl}-T_{ij}T_{kl},\\
 b&=S_{ik}S_{jl}-T_{ik}T_{jl},\\
 c&=S_{il}S_{jk}-T_{il}T_{jk},\\
 0\le D_{ijkl}&\le2\min\{a+b,a+c,b+c\},\qquad a,b,c\ge0 .
 \end{split}
 \tag{ED5}
\]
This is a finite difference inequality, not a derivative at a positive reference edge. All normalizers are those in the exact clock expectations. No ratio of the two Ising partition functions has been discarded.

For any three nonnegative numbers,
\[
 \min\{a+b,a+c,b+c\}^2
 \le\frac43(ab+ac+bc).
 \tag{ED6}
\]
To check it, relabel a>=b>=c. The left side is (b+c)^2. Replacing a by its smaller value b only decreases the right side, and
(4/3)(b^2+2bc)-(b+c)^2=(b-c)(b+3c)/3>=0.
Thus
\[
 D_{ijkl}^2\le\frac{16}{3}(ab+ac+bc).
 \tag{ED7}
\]
Taking only one of the three bounds in ED5 would leave a product of two Hilbert--Schmidt norms after summation, including a possibly growing ||S||_HS. The three-pair minimum removes that disconnected contraction.

## 3. The four-index contraction

For each pair-product difference in ED5,
\[
 a=B_{ij}S_{kl}+T_{ij}B_{kl}
   \le B_{ij}S_{kl}+S_{ij}B_{kl},
 \tag{ED8}
\]
and the corresponding formulas hold for b,c. Entrywise nonnegativity is the reason the products may be compared this way; no Loewner order of B is invoked.

Multiply the upper bounds for a and b and sum over all four indices. Each of the four resulting contractions equals Tr(B^2S^2). For example,
\[
 \begin{split}
 \sum_{i,j,k,l}B_{ij}S_{kl}B_{ik}S_{jl}
 &=\sum_{j,k}(B^2)_{jk}(S^2)_{jk}
   =\operatorname{Tr}(B^2S^2),\\
 \sum_{i,j,k,l}B_{ij}S_{kl}S_{ik}B_{jl}
 &=\sum_{i,l}(B^2)_{il}(S^2)_{il}
   =\operatorname{Tr}(B^2S^2).
 \end{split}
 \tag{ED9}
\]
The other two terms are the same after relabeling indices. Thus sum ab<=4Tr(B^2S^2). The products ac and bc give the identical bound by permuting j,k,l. Consequently ED7 proves the first inequality in ED3.

Finally B^2 is positive semidefinite even though B need not be, and S^2<=Lambda^2 I. Hence Tr(B^2S^2)<=Lambda^2Tr B^2. Equivalently Tr(B^2S^2)=||BS||_HS^2. This proves the second inequality and the square-root version in ED3 without commuting S and B.

The proof remains valid with empty I, zero rates, an empty deleted set, all vertices deleted and all index coincidences. If Lambda=0, S=0 and 0<=T_ij<=S_ij forces T=0, so both sides vanish. The theorem is already meaningful for an unobserved deleted set C, where the weighted covariance difference can have trace zero but nonzero off-diagonal entries.

## 4. The actual initial third-tensor production

Now specialize to the finite original source-pair-plus-vacuum law used by EH and JD. Let X=sum_x b_x sigma_x with b>=0 and not identically zero, V=E_H X^2, and let C denote the vertex set of its complete marked positive component. Its original probability is Q_X(C)=W_X(C)a_C^2/V, where a_C=Z_{H\C}(0)/Z_H(0). The component's detailed current record may first be marginalized to this vertex set, since all functions below depend only on the induced complement. Physical repeated endpoints are retained in that original law.

Use exactly the time-consistent original observation Y_t=t xi+sqrt(t)Z. At field sqrt(Q)y write rho_C(y)=W_X(C)[Z_{H\C}(sqrt(Q)y)/Z_H(sqrt(Q)y)]^2. The adopted finite identity sum_C rho_C(y)=Var_{H,sqrt(Q)y}X is unchanged. Each alternative uses the same surviving couplings and zero signal on C. Let K_H(y),K_C(y) be the weighted third-cumulant tensors and define
\[
 {\cal P}_K(t)=V^{-1}E_{p_t}
        \sum_C\rho_C(Y_t)\|K_H(Y_t)-K_C(Y_t)\|_{\rm HS}^2,
 \qquad
 {\cal J}(0)=E_{{\cal Q}_X}\Gamma_C(0).
 \tag{ED10}
\]
The expectation is under the actual Ising-output mixture p_t; it is not a Gaussian covariance-reference law.

Spin flip gives K_H(0)=K_C(0)=0. Differentiating in the UNSTANDARDIZED y coordinate gives the fourth cumulant with one more weighted index. For each C, the D tensor of ED2 therefore satisfies
\[
 \partial_{y_l}(K_H-K_C)_{ijk}(0)=-D_{C,ijkl}.
 \tag{ED11}
\]
Couple the one-time output marginals with a single original xi and independent Z for this limit. Since Y_t/sqrt(t) tends to Z in that fixed finite coupling, rho_C(Y_t)->rho_C(0)=V Q_X(C), and the leading tensor is -sqrt(t)D_C[Z], one obtains
\[
 \boxed{\quad
 \lim_{t\downarrow0}\frac{{\cal P}_K(t)}{t}
 =E_{{\cal Q}_X}\|D_C\|_{\rm HS}^2
 \le64\Lambda^2{\cal J}(0).
 \quad}
 \tag{ED12}
\]
The Gaussian Z in this small-time expansion is the actual observation noise. It does not replace the law p_t at a fixed positive time.

Here is a finite domination argument for the limit. Every posterior cumulant and its needed field derivatives is globally bounded in this fixed finite model because the signal is bounded. The mean-value formula gives ||K_H(y)-K_C(y)||<=C_H|y|. Further, 0<=rho_C(y)<=sum_D rho_D(y)=Var_yX<=V, the last inequality following from the retained arbitrary-field covariance domination and b>=0. With Y_t=t xi+sqrt(t)Z and 0<t<=1, the scaled square is dominated by a constant times |xi|^2+|Z|^2. There are only finitely many vertex-set complements. Dominated convergence proves ED12. If the finer current record is retained, aggregate its W weights first; no count cutoff is needed.

Thus the zero-field tensor DIFFERENCE which first creates the K-difference-square term is uniformly paid by the old covariance deletion square. This statement does not bound a tensor of either model separately by that deletion square, and it does not provide a uniform positive-time interval.

## 5. What is paid in the initial positive JD remainder

This additional calculation does not estimate the full derivative of J at positive time. It isolates the initial production in the explicit remainder of JD9/13. In the same finite model write
\[
 {\cal R}_C(y)=
 \|K_H(y)-K_C(y)\|_{\rm HS}^2
 +2\langle B_C(y),(2K_H(y)-K_C(y))\mathbin{\cdot}u_C(y)\rangle
 +|u_C(y)|^2\Gamma_C(y),
 \qquad
 {\cal A}_+(t)=V^{-1}E_{p_t}\sum_C\rho_C(Y_t)[{\cal R}_C(Y_t)]_+ .
 \tag{ED13}
\]
All terms and their signs are exactly those of JD; the negative q(C)Gamma and matrix trace terms are not part of this remainder. In this section unadorned B_C and Gamma_C mean their values at zero. Let L be the original positive fourth tensor in ED2 and D_C its deletion difference. Define the symmetric matrix
\[
 (M_C)_{kl}=\sum_{i,j}(B_C)_{ij}(L+D_C)_{ijkl},
 \qquad
 {\cal Q}_C(z)=\|D_C[z]\|_{\rm HS}^2+
         2z^{\mathsf T}M_CB_Cz+
         \Gamma_C|B_Cz|^2 .
 \tag{ED14}
\]
The tensor D_C[z] has three free indices. The use of the symbol cal Q_C for this quadratic polynomial is separate from the original current probability cal Q_X.

Indeed u_C(y)=-B_C y+O(|y|^3), K_H(y)=-L[y]+O(|y|^3), and K_H(y)-K_C(y)=-D_C[y]+O(|y|^3), in this fixed finite model. The zero-field covariance difference is even in y. These expansions imply
\[
 \lim_{t\downarrow0}\frac{{\cal A}_+(t)}t
 =E_{{\cal Q}_X}E_Z[{\cal Q}_C(Z)]_+ ,
 \qquad Z\sim N(0,I).
 \tag{ED15}
\]
For the limit one may couple the correct one-time output marginals using a single original xi and independent Z. That coupling need not be the filtering Brownian path. The same finite domination as in Section 4 applies: bounded posterior derivatives and the vanishing of u,K at zero bound |cal R_C(y)| by a finite-model constant times |y|^2; rho_C<=V and the finite collection of induced complements complete the argument.

Although the expectation of the cross term in cal Q_C is nonnegative, that quadratic form need not be pointwise nonnegative. We therefore bound the POSITIVE PART in ED15, rather than replacing it by a signed expectation. The original fourth-kernel bound from ED4 and F_- >=0 gives
L_ijkl<=2(S_ik S_jl+S_il S_jk), while 0<=D_C<=L. Since B_C is entrywise nonnegative,
\[
 0\le (M_C)_{kl}\le8(SB_CS)_{kl},
 \qquad
 \|M_C\|_{\rm HS}
 \le8\|SB_CS\|_{\rm HS}
 \le8\Lambda^2\sqrt{\Gamma_C}.
 \tag{ED16}
\]
This is an entrywise comparison followed by a norm bound. It does not say that SB_CS is positive semidefinite. No sign of its eigenvalues is needed.

For real matrices, the Gaussian quadratic form uses the symmetric part. Diagonalize that part to obtain E|Z^TAZ|<=||sym A||_1, where ||.||_1 is the matrix trace norm. Convexity and invariance under transpose give ||sym A||_1<=||A||_1, and the Hilbert--Schmidt product inequality gives ||M_CB_C||_1<=||M_C||_HS||B_C||_HS. Consequently
\[
 E_Z|2Z^{\mathsf T}M_CB_CZ|
 \le16\Lambda^2\Gamma_C,\qquad
 E_Z\|D_C[Z]\|_{\rm HS}^2=\|D_C\|_{\rm HS}^2,\qquad
 E_Z\Gamma_C|B_CZ|^2=\Gamma_C^2 .
 \tag{ED17}
\]
The trace-norm product inequality follows directly by singular-value duality and Cauchy--Schwarz for the Hilbert--Schmidt inner product; it has no dimension factor. Applying (a+b+c)_+<=a+|b|+c when a,c>=0, ED3 and ED17 prove
\[
 \boxed{\quad
 \lim_{t\downarrow0}\frac{{\cal A}_+(t)}t
 \le80\Lambda^2{\cal J}(0)+E_{{\cal Q}_X}\Gamma_C(0)^2 .
 \quad}
 \tag{ED18}
\]
Thus both the first third-tensor-square production and its initial cross term have dimension-free relative bounds. A second moment of the original covariance-deletion square remains in the bound on the full positive remainder. No bound on that second moment is supplied here, and ED18 is only a fixed-finite initial coefficient, not the uniform positive-time inequality JD13.

## 6. Critical static corollary and remaining positive-time gap

ED3 is pointwise in the deterministic deleted component and can be averaged with any nonnegative weights. In particular, for every finite member of the actual EH/JD approximation scheme,
\[
 E_{{\cal Q}_X}\|D_C\|_{\rm HS}^2
 \le64\Lambda^2 E_{{\cal Q}_X}\Gamma_C(0).
 \tag{ED19}
\]
The adopted critical scheme uses the original Gaussian source, q_R(i)=w_R(i)/lambda_R on a finite observer set, lambda_R=sum_x w_R(x)G(0,x), and finite free outer boxes before their limit. The retained Schur/Perron estimate gives Lambda<=1. The already published EH/NW interface bounds the original zero-time J budget on the specified SQ list by a constant times
min{sqrt(delta_R),(R^2/lambda_R)delta_R^{2/3}}, in its stated iterated-limsup order.

Applying ED19 to those finite models and then taking the SAME iterated limsups proves the identical vanishing static bound, up to the constant 64, for the fourth-difference tensor square. This is a new finite-comparison consequence of the retained zero-field budget. It neither changes the scale list nor presumes existence of a delta_R->0 branch. It requires no new infinite colored-current construction.

The order of statements is essential. ED12 and ED18 differentiate or expand FIRST in each fixed finite model. ED19 is an inequality between static zero-field quantities and may be passed through the retained limsup scheme. It does not follow that a critical-scale limit can be interchanged with the small-time derivative in ED12 or ED18. A uniform positive-time bound would still have to control the evolving true posterior weights and field-dependent deletion quantities. PG already excludes an unrestricted pointwise replacement by the zero-field square; this note does not claim otherwise.

The extra moment in ED18 and all higher-time remainders remain unpaid. Neither the present constant 64 nor the first production coefficient proves J(t)<=C(t)J(0), proves JD13, or pays the integrated EH17 gate on a fixed positive-time interval. No non-Gaussian Binder floor, susceptibility-scale native capture or conformal covariance theorem is inferred.

## 7. Actual sources and the scope of the deduction

The sole structural comparison used in ED3 is the defect unit's actual work/signed-energy-product.md, Git blob 4b31d0e121b4678328a042b8ca4518afc62bb4b0, 11241 UTF-8 B /303 literal LF, SHA-256 2a3c6eef0db2f492692cfa6b7361482433ebbaad7b013b422488c223f8add4f5. Root freshly read the entire 303-line proof in this continuation and rechecked its normalized character lemma (7), both replica identities (13)--(14) and fourth comparison (16) for this deduction. Its companion msg/signed-energy-product-review.md, ea7d2b39e8d9b95ac7eef359b0dc595babf773ef, 9803 B /163 LF, SHA-256 05986342cb7a4136782fc46922cd8bb50e5c240f15c409275679bab60f04f6b6, was also freshly read in full. Both were fetched by exact paths at commit 24d83b0cf1733542643f25404c0ed8aa1cc61afe and matched completely. The finite proof is adopted from that actual manuscript, not attributed to a newly read original Ginibre paper.

For overlap and scope, root also freshly read ALL 439 lines of defect work/clock-response-comparison.md, actual fa55a2f5fac5706894c341cd2389f0f0d99fa9e7, 17479 B /439 LF, SHA-256 242b24689c1c2936c32651696449c3e246c4d6e710bc19e3294b226242e00f93. It proves local positive/signed derivatives, a sequential deletion product budget and higher connected energy responses. Its positive-reference relative derivative constants require positive inserted reference couplings and do not supply a spatial sum over all inserted positions. The related msg/clock-higher-response-bound.md, 96eb3bff14d6feaf4675ea62af3a98ed15f4380b, 10518 B /329 LF, was inspected only through lines 1--85; its equivalent full higher-response proof was read in the 439-line synthesis. No new full reading of that 329-line source or all its separate reviews is claimed. These local-response results are context, not replacements for ED5--ED9. A separate thermal-shell manuscript was screened by headings and matched passages only and is not a proof input.

The exact own field/current interface is work/posterior-covariance-deletion-drift.md, published at 4adf61fde8dcc94bd7e7745b34297bf7d633931b, canonical 713f393b2ff17612fb34fd4ea2d9e3160d1e7edf, 17094 B /208 LF, SHA-256 0d75eff3ab8cfd7a4b22b3aa377781064a1c87750662423e5a603456501cde32. Root read its complete raw 208 lines and its complete independent review; the two canonical history/navigation additions leave all mathematical text unchanged. The final review is 46fb5be2abe88dadfcbf2aca38768db80de68831, 35016 B /162 LF. Root is a disclosed JD coauthor, so this is an adopted already reviewed input, not an independent review of root's own work.

The preceding work/true-likelihood-escort-covariance-bridge.md is published at d54f83ead008ad463246fe6610b0905291a4c153, canonical fcadb26f846610e5e80834f49844d4d065aa0119, 22226 B /235 LF. Its exact likelihood and original-current weights, entrywise covariance domination and retained NW static critical budget are used with their stated qualifications. Root's complete EH raw235 reading and bounded DSS primary scope are retained; the original NW388/review273 source identities and reading history remain in EH/JD and their published reviews. No new complete NW ancestor audit or stronger primary theorem is asserted here.

This deduction has been checked by finite algebra and explicit tensor contractions. No numerical experiment, finite scan or enumeration supplies it. The local clock methods retain the other unit's authorship and proof credit; the weighted difference norm and its finite Gaussian-channel production consequences are the new composition recorded here, without a historical novelty claim. Root's role in this new text is author-side. Independent review and any actual storage or publication occur after this author freeze. The original non-Gaussian conformal-limit target remains OPEN. The raw manuscript was subsequently saved as c480ed8499c1c207a4f13868bfa18e56f47eaadd and fully read back at 2026-10-08 12:12:47 UTC. The separately preserved complete raw-review prefix is e9dac31363f05a2dfffa5c318c425a3c155222bb, 28669 B /139 LF, SHA-256 f83142a4df341fa87523a2264335c8233477c22a363818006746748ec6982482, with actual full readback at 2026-10-08 12:21:28 UTC. Exact canonical binding and repository publication are later distinct actions.
