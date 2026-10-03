# Resolvent transport of the fourth Ursell tensor under strengthening

Research date: 2026-10-04. Read remote baseline: `ce75b4a2e564ed3418db4fb697d3c01a65d4726d`. The previous response metric controls weakening because the original raw defect dominates every weakened model's defect. It explicitly did not supply that domination after strengthening. This note bounds the strengthened defect by a positive, computable transport of the ORIGINAL fourth Ursell tensor. The sixth-Ursell sign is the essential additional input. The companion applies the result to a signed box of local thermal perturbations. No critical lower bound or conformal scaling limit is proved.

## 1. Conventions and the external sign theorem

Work on a finite vertex set with free boundary, zero field, finite pair couplings K_ij>=0 and no self-interaction. Zero edges can be included. G_K(i,j)=E_K sigma_i sigma_j is the covariance matrix. Write

\[
 U_K(i,j,k,l)=-\kappa_K(\sigma_i,\sigma_j,\sigma_k,\sigma_l),
 \qquad D_K(w)=U_K[w,w,w,w],\qquad V_K(w)=w^TG_Kw.
 \tag{1}
\]

All four labels, and the labels in higher cumulants below, may repeat. U is ENTRYWISE nonnegative, not asserted to be positive semidefinite after flattening pairs. For a nonnegative source w, D_K(w)=3V_K(w)^2-E_K M_w^4.

The used sign input is

\[
 U_K\ge0,\qquad \kappa_K(\sigma_{i_1},\ldots,\sigma_{i_6})\ge0.
 \tag{2}
\]

It is the k=2,3 case of the zero-field sign theorem attributed to Shlosman in Camia--Jiang--Newman (CJN), *Monotonicity of Ursell functions in the Ising model*, arXiv:2207.12247v2, equation (6). Theorem 1, equation (7), also gives monotonicity of U in each nonnegative coupling; that additional theorem is used for signed boxes/deleted graphs in the companion. The hypotheses and the repeated-label extension are explicit in that primary source. Neither sign theorem is claimed new or independently proved by the finite checker. In particular, repeated single-site fourth and sixth cumulants at zero coupling are -2 and 16; they are NOT zero.

Fix a symmetric entrywise nonnegative matrix H with zero diagonal, and set K(t)=K+tH, where an unordered edge ij is increased by t H_ij (there is no extra factor two). Let G_0=G_K. A strengthened edge need not have positive original coupling in this finite theorem. Such new edges are NOT used to change the fixed nearest-neighbor target later.

## 2. Exact differential identities and two cooperative comparisons

Let F_K(z)=log E_K exp(sum_i z_i sigma_i), up to a z-independent normalizer. Differentiating the unnormalized log partition function gives

\[
 \partial_{K_{ij}}F=F_{ij}+F_iF_j.
\]

Two and four z derivatives at z=0, using spin-flip symmetry, give the exact formulas

\[
 \dot G_{ab}=(G H G)_{ab}
                  -\sum_{i<j}H_{ij}U(a,b,i,j),                     \tag{3}
\]

\[
 \dot U(a_1,a_2,a_3,a_4)
 =\sum_{r=1}^4\sum_v(GH)_{a_rv}
           U(a_1,\ldots,a_{r-1},v,a_{r+1},\ldots,a_4)
  -\sum_{i<j}H_{ij}\kappa_6(a_1,a_2,a_3,a_4,i,j).                  \tag{4}
\]

The first product derivative has two terms. The second has eight terms, indexed by choosing one of the four external labels and one of the edge endpoints. This accounts for all coefficients in (3)--(4), including coinciding labels. These identities are not thermal derivatives of a source or normalization which also changes with t.

By (2), G is a subsolution of the entrywise-cooperative Riccati equation R'=RHR; U is a subsolution of a positive linear evolution on four tensor slots. This is a pointwise comparison in a finite positive cone, not a Loewner differential inequality for the true covariance.

Put mu=rho(G_0 H). For 0<=t mu<1 define

\[
 P_t=(I-tG_0H)^{-1},\qquad
 R_t=P_tG_0=G_0(I-tHG_0)^{-1}.                                  \tag{5}
\]

All entries of P_t and R_t are nonnegative by the convergent Neumann series, and R_t'=R_tHR_t. Matrix multiplication order is important. Finite covariance matrices are positive definite because every spin configuration has positive weight; padded deleted matrices may instead be singular and can be handled on their surviving vertices.

**Theorem 1 (tensor transport).** Throughout this interval,

\[
 \boxed{G_{K+tH}\le R_t\quad\hbox{entrywise},\qquad
 U_{K+tH}\le P_t^{\otimes4}U_K\quad\hbox{entrywise}.}              \tag{6}
\]

Consequently, for any four nonnegative source vectors w^1,...,w^4,

\[
 \boxed{U_{K+tH}[w^1,w^2,w^3,w^4]
 \le U_K[P_t^Tw^1,P_t^Tw^2,P_t^Tw^3,P_t^Tw^4].}                 \tag{7}
\]

In particular the right side is the ORIGINAL model's defect at the transported source, not at the untransported source.

**Proof.** On any compact subinterval of t mu<1 the polynomial vector field X -> XHX is locally Lipschitz and order preserving on nonnegative entries. Equation (3) and the standard first-crossing argument (or a strictly positive epsilon supersolution followed by epsilon down to zero) give G_t<=R_t. Let L_t be the sum of the four single-slot matrices G_tH. Equation (4) gives U_t'<=L_t U_t. Its finite linear propagator has nonnegative entries: Picard iteration, after adding a sufficiently large scalar diagonal if necessary, proves comparison. Replacing G_t by R_t only increases the generator. Since P_t'=R_tH P_t and P_0=I, the resulting four-slot propagator is exactly P_t^{tensor4}. This proves (6). Contracting with nonnegative sources gives (7), including the transpose. No continuum/time differentiation exchange occurs. QED.

## 3. A checkable scalar criterion and the ORIGINAL bubble norm

Let D contain all endpoints of H. Take w>=0, nonzero, with w_i>0 for i in D; w may vanish elsewhere. Set F=G_0w and suppose

\[
 (HF)_i\le\lambda w_i\quad\hbox{for every }i,\qquad
 0\le\lambda<\infty.                                           \tag{8}
\]

The rows outside D are zero. The spectral radius of G_0H equals that of H_D(G_0)_{DD}; its nonzero eigenvalues do not depend on the zero outside rows. Since H_D(G_0)_{DD}w_D<=H_DF_D<=lambda w_D, the positive-vector bound proves mu<=lambda. No lower bound on the NUMERICAL SIZE of w_i or F_i enters. If a source vanishes at changed endpoints, use the general tensor theorem with a separate spectral-radius certificate instead; (8) alone need not control a source-disconnected block with zero w.

For s=1-t lambda>0, Neumann positivity and (8) give P_t^T w<=w/s. GKS, (6)--(7), and nonnegative source contraction then imply

\[
 \boxed{V_0\le V_t\le V_0/s,\qquad
 F_0\le F_t\le F_0/s,\qquad
 D_0\le D_t\le D_0/s^4.}                                      \tag{9}
\]

The upper fourth bound is about a fixed positive SOURCE. It does not claim U_t(i,j,k,l)<=s^(-4)U_0(i,j,k,l) for each set of labels; tensor transport can create nonzero entries from initially disconnected labels.

Write B_t=||(G_t(i,j)^2)_(i,j in D)||_op. A further useful estimate is

\[
 \boxed{B_t\le B_0/s^2.}                                      \tag{10}
\]

To prove it, restrict to D and let T=G_0^(1/2) H G_0^(1/2) on that space. Its nonzero spectrum agrees with HG_0. Its largest eigenvalue is at most lambda. Thus the GAUSSIAN MAJORANT has the Loewner bound

\[
 0\preceq R_t=G_0^{1/2}(I-tT)^{-1}G_0^{1/2}\preceq G_0/s.
\]

Negative eigenvalues of T cause no difficulty. By the Schur product theorem,

\[
 (G_0/s)\circ(G_0/s)-R_t\circ R_t
 =(G_0/s-R_t)\circ(G_0/s+R_t)\succeq0.
\]

Finally G_t<=R_t ENTRYWISE implies ||G_t circ G_t||<=||R_t circ R_t||: test a symmetric nonnegative matrix on absolute vectors and use its largest eigenvalue. This proves (10). It does not claim either G_t-G_0 or R_t-G_t is PSD. The restriction to D is valid because only couplings inside D change, so (3) closes on its DD covariance block.

## 4. Sharp source amplification in a nonlocal comparison family

The exponent four in (9) cannot be reduced uniformly in t in this class. The example is a comparison family, not a modification of the cubic critical model.

Start with n independent spins and M_n=n^(-1/2)sum_i sigma_i, so V_0=1 and D_0=2/n. Add K_ij=theta/n for i!=j, with a FIXED 0<theta<1. This is exactly reweighting by exp(theta M_n^2/2), up to a constant. Condition (8) has lambda=theta(1-1/n), and (9) predicts D_theta<=2/[n(1-theta+theta/n)^4]. In fact

\[
 \boxed{V_\theta\longrightarrow(1-\theta)^{-1},\qquad
 nD_\theta\longrightarrow2(1-\theta)^{-4}.}                    \tag{11}
\]

Here is a direct first-order calculation, rather than an appeal to numerical mean-field asymptotics. With s=1-theta, the Hubbard--Stratonovich identity gives the unnormalized source transform

\[
 Z_n(h)=\frac1{\sqrt{2\pi\theta}}\int_{\mathbb R}
 e^{-(y-h)^2/(2\theta)}\cosh(y/\sqrt n)^n\,dy.
\]

For real y, 0<=y^2/2-n log cosh(y/sqrt n)<=y^4/(12n). The lower log-cosh bound follows by integrating tanh x>=x-x^3/3, whose derivative inequality is x^2-tanh^2x>=0. Hence the first-order expansion under this Gaussian integral is dominated, including its first four h derivatives, since those derivatives only produce polynomial factors in y-h. Completing the square gives

\[
 \log\frac{Z_n(h)}{Z_n(0)}
 =\frac{h^2}{2s}-\frac{\theta h^2}{2ns^3}
                    -\frac{h^4}{12ns^4}+o(n^{-1}),             \tag{12}
\]

with the remainder tending to zero after multiplication by n and up to four h derivatives near zero. The fourth Gaussian moment used here is 3b^2+6ba^2h^2+a^4h^4, with a=1/s and b=theta/s. Equation (11) follows. Thus D_theta/D_0 tends to (1-theta)^(-4), attaining the scalar transport factor asymptotically for each theta. Any proposed power smaller than four with a constant uniform over theta<1 fails by taking theta up to one after the large-n limit. The subcritical Curie--Weiss family also shows that preserved Gaussianity need not mean preserved variance: the limit is N(0,(1-theta)^(-1)). Uniform integrability of this fixed subcritical quadratic tilt follows from E exp(alpha M_n^2/2)<= (1-alpha)^(-1/2) for alpha<1, by Gaussian integration and cosh x<=exp(x^2/2).

The resolvent-range condition cannot simply be omitted. Add instead K_ij=8/n and keep M_n. The total magnetization S has probability of |S|<=4n/5 at most

\[
 2^{n-1}e^{-36n/25}\le\tfrac12(2/3)^n=:r_n,
\]

because there are at most 2^n configurations, while the two aligned configurations lower-bound the normalizer. The last inequality follows from e^(36/25)>3 using three positive Taylor terms. Since |M_n|<=sqrt n,

\[
 D_4(M_n)\ge n^2\left[\frac{768}{625}(1-r_n)^2-1\right].       \tag{13}
\]

The bracket tends to 143/625>0, while D_0=2/n. Individual added couplings tend to zero, but their collective comparison eigenvalue tends to eight, outside the allowed range. This guard has growing degree and long-range interactions. It does not disprove a local cubic-lattice strengthening theorem.

## 5. Evidence and limits

The standalone checker computes moments directly from spin weights; it computes the fourth derivative by differentiating those moments, and independently computes the sixth cumulant by its even set partitions. Repeated labels and zero initial edges are explicit. It compares finite strengthened covariance and FOUR-TENSOR values with rational resolvents, checks the transpose pullback of sources, and verifies the bubble bound by exact PSD elimination of the majorant. Actual coupling increments are arctanh of rational numbers; rational upper bounds are used only in the positive comparison matrix. A separate magnetization histogram handles the Curie--Weiss checks. The asymptotic sharpness statement rests on the dominated integral proof, not on these finite values.

The theorem bounds enhancement of an existing raw defect; it supplies no positive defect for the original critical model. It also does not identify the Riccati majorant with the true Ising covariance or a continuum Green function. Mixed fields and non-pair interactions are outside the scope. No independent-agent, proof-assistant or literature-wide novelty certification is claimed.
