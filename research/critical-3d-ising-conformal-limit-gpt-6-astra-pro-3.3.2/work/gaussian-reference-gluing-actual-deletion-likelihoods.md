# Gaussian-reference gluing for actual deletion likelihoods

Research date: 2026-10-08 UTC. Unit Ising 3.3.2. New author manuscript by branch_energy_audit, with substantive contributions from this unit's root: root proposed upgrading the matched-density interpolation by the stronger-channel Gaussian hypercontractive map, and requested the uniform normalized-strength formulation and the precise original-law passages. The Gaussian likelihood gluing, the covariance-path fourth-norm estimate, and their combination with the static current tail were developed here. This is an author contribution, not a second independent review of DO, GE, EH or PN. Complete independent review of this exact manuscript is pending. The canonical links the [complete nonauthor review](review-gaussian-reference-gluing-actual-deletion-likelihoods.md), which found no required mathematical, normalization or scope correction. Author-freeze statements in this paragraph are historical; the review and subsequent immutable-object preservation are separate later acts.

The result fills a particular positive-time likelihood gap on a hypothetical Gaussianizing branch. Uniform matched-density estimates for genuine free holes, supplied by peer DO, combine with the original-current exponential tail supplied by this unit's GE to control the SECOND moment of the ratio between two actual output laws. The Gaussian references are intermediate measures only. The result retains the original Gaussian source, observation rates, pair-source-plus-vacuum law and SQ sequence. It supplies neither a native information lower bound nor the required positive Binder floor.

## 1. Parameters, inputs and the actual quantities

Use the prescribed critical free nearest-neighbor Ising model on Z^3 and exactly the SQ radii used by DO and GE. Write
\[
 w_i=e^{-|i|_2^2/(2R^2)},\quad W_R=\sum_iw_i,\quad
 \lambda_R=\sum_iw_iG(0,i),\quad q_i=w_i/\lambda_R,\quad
 X_w=\sum_iw_i\sigma_i,\quad V_R=E X_w^2,\quad -\kappa_4(X_w)=2V_R^2\delta_R.
 \tag{GX1}
\]
All these are ORIGINAL full-lattice quantities. In particular the rates q are never renormalized on a finite box, surviving domain, observation window or deleted component. A branch with delta_R tending to zero is an additional hypothesis within the same SQ list; its existence is not asserted.

For an induced free domain H, set zeta_i^H=sigma_i on H and zero off H. In a finite observation window I, let
\[
 Y_i=\sqrt{tq_i}\,\zeta_i^H+N_i,\quad
 p_{H,I,t}=\mathcal L(Y_I),\quad
 S_{H,I}=(\sqrt{q_iq_j}\,G_H(i,j))_{i,j\in I},\quad
 Q_{H,I,t}=N(0,C_{H,I,t}),\quad C_{H,I,t}=I_I+tS_{H,I}.
 \tag{GX2}
\]
The noises are independent standard Gaussians, independent of the spins. Deleted spins have zero signal and therefore pure observation noise, rather than fair-spin signals. Zero extension is used in G_H. For every such domain, 0<=S_H,I<=I_I in the sense of quadratic forms. Indeed its nonnegative entries are bounded by those of the original covariance, and the original Schur vector sqrt(w_i) gives norm at most one. Applying the absolute-value quadratic form handles signed vectors. This does NOT assert a Loewner comparison between two domain covariances.

We adopt DO10, DO14 and the genuine-domain passages in DO Section 5. There is a fixed 0<alpha_0<=1/64 and a nonnegative bounded sequence e_R, tending to zero on the stated delta_R-to-zero branch, such that uniformly over genuine free H and finite I,
\[
 \begin{split}
 E_{Q_{H,I,t}}\nu_{H,I,t}^{\,p},\
 E_{Q_{H,I,t}}\nu_{H,I,t}^{-r}
 &\le e^{C_{p,r,\alpha_0}t^3},
 \quad \nu_{H,I,t}=dp_{H,I,t}/dQ_{H,I,t},\\
 E_{Q_{H,I,t}}|\nu_{H,I,t}-1|^2&\le t^3 e_R,
 \qquad 0<t\le\alpha_0.
 \end{split}
 \tag{GX3}
\]
The first line is used only for fixed exponents with max(p,r) alpha_0<1. In particular inverse exponents 2 and 4 are allowed. The second line is used also at the stronger strength 4t, only when 4t<=alpha_0. DO's e_R uses the ORIGINAL Binder defect and original normalizers uniformly in H; it is not an unpunctured-only estimate. At t=0 every density in GX3 equals one. The all-degree cumulant construction of e_R remains a credited DO input, not a theorem reproved here.

For domains H_0,H_1 on the same original lattice, put
\[
 \Gamma_I(H_0,H_1)=
 \sum_{i,j\in I}q_iq_j\{G_{H_1}(i,j)-G_{H_0}(i,j)\}^2 .
 \tag{GX4}
\]
The finite deterministic theorem proved below is
\[
 \boxed{\quad
 \chi^2(p_{H_1,I,t}\Vert p_{H_0,I,t})
 \le C\{t^3e_R+t^2\Gamma_I(H_0,H_1)\}
           e^{K t^2\Gamma_I(H_0,H_1)},
 \qquad 0\le t\le t_0:=\min\{\alpha_0/4,1/16\}.
 \quad}
 \tag{GX5}
\]
Here C,K are independent of H_0,H_1,I,R and t in the stated range. Interchanging H_0,H_1 gives the same bound. The covariance difference can have both positive and negative eigenvalues. The theorem does not require a deterministic, scale-uniform bound on Gamma.

For the current average, in a nonempty finite free box Lambda use the ORIGINAL ordered endpoint law
w_a w_b G_Lambda(a,b)/V_{R,Lambda}, where V_{R,Lambda}=E_Lambda(sum_{a in Lambda}w_a sigma_a)^2>0, followed by an original current with sources {a} triangle {b} and an independent original vacuum current. Let C be their complete positive-union component containing the physical marked root a. A repeated physical root remains present, including a singleton if isolated. Denote this law by mathcal Q_{R,Lambda}. Its actual infinite-volume complete-record limit is mathcal Q_R, as supplied by DO22 through ID. It is not a double-vacuum law, a native odd-component law, or a four-source collision-conditioned law. Output spins and noises are fresh and independent of the current record.

For H_0=Lambda and H_1=Lambda minus C, let Gamma_Lambda,C include all coordinates of Lambda, and m_{R,Lambda}=E_mathcalQ Gamma_Lambda,C. GE gives constants c>0,M<infinity independent of R and of sufficiently large Lambda at each fixed R such that
\[
 \begin{split}
 &E[\Gamma\,1_{\{\Gamma>x\}}]\le M e^{-cx},\qquad
 m=E\Gamma\le M,\\
 &E[\Gamma e^{\theta\Gamma}]
 \le\frac{c}{c-\theta}M^{\theta/c}m^{\,1-\theta/c},
 \qquad 0<\theta<c.
 \end{split}
 \tag{GX6}
\]
The tail statement is for every x>=0. Enlarging M if necessary covers every member. At m=0, Gamma is zero almost surely and the second line is interpreted as zero. The discrete diagonal is included in GE's weak-L2 kernel count. This is a static ORIGINAL-current estimate, not a field-dependent posterior estimate.

Choose a fixed t_*>0, independent of R and Lambda, so that
\[
 t_*\le t_0,\qquad Kt_*^2\le c/2 .
 \tag{GX7}
\]
The averaged conclusion will hold uniformly for all 0<t<=t_*, including strength schedules tending to zero.

## 2. A self-contained matched L4 improvement

We first justify the Gaussian hypercontractive step used here. Let P_s be the standard Gaussian Ornstein--Uhlenbeck semigroup, whose correlation parameter is e^{-s}. Write Ent_gamma(F)=E_gamma[F log(F/E_gamma F)]. For a smooth bounded positive F bounded away from zero and with bounded derivatives, Gaussian integration by parts, the commutation gradient P_s=e^{-s}P_s gradient, and Cauchy--Schwarz give
\[
 \begin{split}
 \operatorname{Ent}_\gamma(F)
 &=\int_0^\infty E_\gamma
       \frac{|\nabla P_sF|^2}{P_sF}\,ds\\
 &\le\int_0^\infty e^{-2s}E_\gamma
       P_s\!\left(\frac{|\nabla F|^2}{F}\right)\,ds
 =\frac12 E_\gamma\frac{|\nabla F|^2}{F}.
 \end{split}
 \tag{GX8}
\]
The entropy at infinite semigroup time is zero since P_sF tends to its mean; all integrations above are legitimate for the stated bounded class. Smooth cutoff, addition of a positive constant and monotone/truncation approximation extend the resulting inequalities to the functions with finite norms used below.

First take f smooth, positive, bounded, bounded away from zero, with bounded derivatives. For h_s=P_sf and r(s)=1+e^{2s}, logarithmic differentiation of its L^{r(s)} norm gives
\[
 \frac{d}{ds}\log\|h_s\|_{r(s)}
 =\frac{r'}{r^2}\,
    \frac{\operatorname{Ent}_\gamma(h_s^r)}{E h_s^r}
 -(r-1)\frac{E h_s^{r-2}|\nabla h_s|^2}{E h_s^r}\le0.
 \tag{GX9}
\]
Indeed GX8 applied to h_s^r bounds the entropy by (r^2/2) E h_s^{r-2}|gradient h_s|^2 and r'=2(r-1). Initially r=2; at e^{-s}=1/sqrt(3), r=4. For signed f use |P_sf|<=P_s|f| and approximation in L2. Thus the scalar-correlation Mehler operator T_{1/sqrt(3)} is a contraction from L2(gamma) to L4(gamma), in every finite dimension with the same constant.

If a symmetric Gaussian correlation matrix M has norm at most 1/sqrt(3), factor T_M=T_{sqrt(3)M}T_{I/sqrt(3)}. The first factor is a Gaussian Markov operator preserving gamma and hence an L4 contraction by conditional Jensen. This proves ||T_M f||_4<=||f||_2. The Mehler representation can be defined by Mx+(I-M^2)^{1/2}Z; its composition identity follows by Gaussian covariance addition. The matrices used next are positive functions of a single covariance, so no correlation-matrix ambiguity arises.

Fix a domain H and a finite window I. Write S=S_H,I. The strong channel at strength 4t is degraded to the weak channel at t by
Y=Y_4/2+sqrt(3/4)N', using an independent Gaussian N'. The same degradation maps the matched Gaussian reference Q_{4t} to Q_t. In their respective standard Gaussian coordinates its correlation is
\[
 M=\tfrac12(I+tS)^{-1/2}(I+4tS)^{1/2},\qquad
 \|M\|^2\le\frac{1+4t}{4(1+t)}\le\frac{17}{65}<\frac13 .
 \tag{GX10}
\]
The bound holds for t<=1/64, as is automatic here. Both matrix factors are functions of this same S. The weak matched likelihood minus one is exactly T_M applied to the strong matched likelihood minus one, by conditioning the Gaussian reference degradation. Therefore GX3 at strength 4t, not a conjectured bound on higher density powers, gives
\[
 \boxed{\quad
 \|\nu_{H,I,t}-1\|_{L^4(Q_{H,I,t})}^{\,2}
 \le \|\nu_{H,I,4t}-1\|_{L^2(Q_{H,I,4t})}^{\,2}
 \le64t^3 e_R,\qquad 0\le t\le t_0 .
 \quad}
 \tag{GX11}
\]
Whitening merely identifies these norms; it does not identify different domains' physical observation coordinates. The subtraction of one is retained through the Markov operator. This is the step for which root supplied the stronger-channel proposal; GX8--GX11 prove the needed analytic input rather than treating hypercontractivity as an unverified citation.

## 3. Gaussian ratio moments and a fourth-norm difference estimate

Let C_0=I+tS_0 and C_1=I+tS_1 for two domains. Both lie between I and (1+t)I. Whiten only by C_0 and put
D=C_0^{-1/2}(C_1-C_0)C_0^{-1/2}, v=Tr(D^2).
Then ||D||<=t and v<=t^2 Gamma_I. The norm assertion uses -I<=S_1-S_0<=I, which follows from the two separate bounds 0<=S_j<=I. It does not require S_1-S_0 to have one sign. The Hilbert--Schmidt assertion uses ||C_0^{-1/2}||<=1.

Let L_s=dN(0,I+sD)/d gamma, for 0<=s<=1. Direct Gaussian integration in an eigenbasis of the single symmetric matrix D gives
\[
 \begin{split}
 L_s(x)&=\det(I+sD)^{-1/2}
 \exp\{\tfrac12x^T[I-(I+sD)^{-1}]x\},\\
 E_\gamma L_s^p
 &=\det(I+sD)^{-(p-1)/2}
   \det(I-(p-1)sD)^{-1/2}
 \le e^{C_pv},\qquad p\in\{4,6\}.
 \end{split}
 \tag{GX12}
\]
The exact moment formula requires I-(p-1)sD positive definite, which follows from (p-1)t<1; t<=1/16 is sufficient for both exponents. To prove the last bound, the logarithmic scalar contribution is
f_p(d)=-(p-1)log(1+d)/2-log(1-(p-1)d)/2.
It has f_p(0)=f_p'(0)=0 and uniformly bounded second derivative for |d|<=1/16. Taylor's theorem and summation give C_p Tr(D^2), uniformly in s and the dimension. No determinant involving two assumed-commuting domain covariances was used.

The smallness of the difference L_1-1 needs a further calculation; bounded moments alone would lose the factor t^2. The score along s is
a_s(x)=partial_s log L_s(x)
=-Tr((I+sD)^{-1}D)/2+x^T(I+sD)^{-1}D(I+sD)^{-1}x/2.
Under the normalized measure with density L_s^4/E L_s^4 relative to gamma, x is centered Gaussian with covariance
B_s=(I+sD)(I-3sD)^{-1}.
Writing x=B_s^{1/2}z and
M_s=D[(I+sD)(I-3sD)]^{-1}, we obtain
\[
 \begin{split}
 E_{(4,s)}a_s
 &=\frac{3s}{2}\operatorname{Tr}
       \{D^2[(I+sD)(I-3sD)]^{-1}\},\\
 a_s-E_{(4,s)}a_s
 &=\tfrac12(z^TM_sz-\operatorname{Tr}M_s),\qquad
 \|M_s\|_{\rm HS}\le C\sqrt v,\quad
 |E_{(4,s)}a_s|\le Cv .
 \end{split}
 \tag{GX13}
\]
All denominators stay bounded away from zero. For a symmetric M and standard Gaussian z, independence in its eigenbasis gives
E(z^TMz-Tr M)^4=12(Tr M^2)^2+48Tr M^4.
Consequently the centered expression with factor one half has fourth norm at most (15/4)^{1/4}||M||_HS. Thus ||a_s||_{L4((4,s))}<=C(sqrt(v)+v).

Since partial_s L_s=L_sa_s, GX12 and Minkowski's integral inequality now yield
\[
 \begin{split}
 \|L_1-1\|_{L^4(\gamma)}
 &\le\int_0^1(E_\gamma L_s^4)^{1/4}
                  \|a_s\|_{L^4((4,s))}\,ds
 \le C(\sqrt v+v)e^{C_4v/4},\\
 \boxed{\quad
 \|L_1-1\|_{L^4(\gamma)}^2
 \le C v e^{K_Gv}.
 \quad}
 \end{split}
 \tag{GX14}
\]
Here v+v^2<=v e^v absorbs the polynomial, with an enlarged fixed constant. At v=0 the ratio is identically one. Differentiation and integration are legitimate in finite dimension because the strict positive-definiteness margins above leave every polynomial score factor integrable under the displayed fourth tilts, uniformly over 0<=s<=1. Orthogonal diagonalization is only of D. This proves the estimate even for noncommuting S_0 and S_1.

Returning to physical coordinates, let L=dQ_1/dQ_0. Norms against Q_0 become the preceding norms against gamma. In particular E_{Q_0}L^6<=exp(C_6 t^2 Gamma_I) and ||L-1||_4^2<=C t^2 Gamma_I exp(K_G t^2 Gamma_I).

## 4. Gluing the two actual densities without changing the likelihood direction

Use densities nu_j=dp_j/dQ_j on the same physical coordinates, with Q_1=LQ_0. Positivity of the finite Gaussian-mixture densities gives the exact identity and elementary split
\[
 \begin{split}
 \chi^2(p_1\Vert p_0)
 &=E_{Q_0}\frac{(\nu_1L-\nu_0)^2}{\nu_0}
 \le3(T_A+T_G+T_H),\\
 T_A&=E_{Q_0}\frac{(\nu_1-1)^2L^2}{\nu_0},\quad
 T_G=E_{Q_0}\frac{(L-1)^2}{\nu_0},\quad
 T_H=E_{Q_0}\frac{(\nu_0-1)^2}{\nu_0}.
 \end{split}
 \tag{GX15}
\]
The first measure change and the two Cauchy--Schwarz steps in its nontrivial term are
\[
 \begin{split}
 T_A
 &=E_{Q_1}\{(\nu_1-1)^2L/\nu_0\}\\
 &\le\|\nu_1-1\|_{L^4(Q_1)}^2
            (E_{Q_1}L^2\nu_0^{-2})^{1/2}\\
 &=\|\nu_1-1\|_{L^4(Q_1)}^2
            (E_{Q_0}L^3\nu_0^{-2})^{1/2}\\
 &\le\|\nu_1-1\|_{L^4(Q_1)}^2
            (E_{Q_0}L^6)^{1/4}(E_{Q_0}\nu_0^{-4})^{1/4}.
 \end{split}
 \tag{GX16}
\]
The fourth norm of nu_1 is against its OWN reference Q_1. No unjustified transfer of a matched moment to Q_0 occurs. For the remaining terms,
T_G<=||L-1||_{L4(Q_0)}^2(E_{Q_0}nu_0^{-2})^{1/2}
and
T_H<=||nu_0-1||_{L4(Q_0)}^2(E_{Q_0}nu_0^{-2})^{1/2}.
The inverse moments are those of the denominator's genuine-domain output. GX3, GX11, GX12 and GX14 prove GX5 after enlarging C and taking K>=max(K_G,C_6/4,1). Empty windows give zero divergence; t=0 gives zero directly. The argument also proves the exchanged direction with the SAME constants, since it uses the same bounds at both endpoints.

## 5. Averaging the Gaussian price under the original current probability

For any family satisfying GX6, 0<=theta<=c/2 implies
E Gamma e^{theta Gamma}<=C sqrt(m) and E e^{theta Gamma}<=C, with constants uniform for 0<=m<=M. For 0<m<=1, the exponent 1-theta/c is at least one half; for 1<m<=M a fixed enlarged constant handles the remaining compact interval. At theta=0 the same conclusions follow from m<=M. At m=0 they follow directly. The exponential bound uses e^{theta Gamma}-1<=theta Gamma e^{theta Gamma}.

For a finite original box Lambda, Gamma_I(Lambda,Lambda minus C)<=Gamma_Lambda,C. Applying GX5, then GX6 and GX7, gives
\[
 \begin{split}
 E_{\mathcal Q_{R,\Lambda}}
 \chi^2(p_{\Lambda\setminus C,I,t}\Vert p_{\Lambda,I,t})
 &\le Ct^2\{t e_R+\sqrt{m_{R,\Lambda}}\},\\
 \sup_{0<t\le t_*}\ \sup_{I\ {\rm finite}}\ 
 t^{-2}E_{\mathcal Q_{R,\Lambda}}
 \chi^2(p_{\Lambda\setminus C,I,t}\Vert p_{\Lambda,I,t})
 &\le C\{t_*e_R+\sqrt{m_{R,\Lambda}}\}.
 \end{split}
 \tag{GX17}
\]
Finite I outside Lambda contributes only common pure noise in those coordinates. The exchanged divergence obeys the same bound. This is an average over the actual finite law with endpoint normalizer V_{R,Lambda}. There is no factor from source joining, no replacement of that normalizer by V_R inside the finite law, and no posterior reweighting of the current record.

Fix R before exhausting Lambda. DO22 gives total variation on the countable complete marked-record space. For a fixed finite component C, genuine free-domain covariance convergence and summability of q give Gamma_Lambda,C -> Gamma_C. Both are bounded by (sum q)^2 at this FIXED R. Define the finite-box functions on the common space using C intersect Lambda when needed. The total-variation error is bounded by twice this fixed-R bound times the total variation, and the residual pointwise error tends to zero by bounded convergence over countably many finite records. Thus the DO25 passage gives
\[
 m_{R,\Lambda}\longrightarrow m_R:=E_{\mathcal Q_R}\Gamma_C,
 \qquad 0\le m_R\le C\sqrt{\delta_R}.
 \tag{GX18}
\]
The same argument passes E Gamma e^{theta Gamma} and E e^{theta Gamma} at each fixed R, using their finite deterministic bounds on 0<=Gamma<=(sum q)^2. These bounds need not be uniform in R to perform this passage. The resulting exponential estimates are uniform in R because their finite-box RIGHT sides in GX6 were uniform. This proves the actual infinite-current version of GX6 without sampling an infinite conditional exterior or interchanging a scale limit with current construction.

Taking the outer limsup in GX17 therefore bounds its left side by C(t_*e_R+delta_R^{1/4}). The supremum over the already normalized strengths and over finite I can remain inside that limsup, because the finite bound is uniform in both.

## 6. Complete actual outputs and the resulting uniform positive-time budget

For a fixed finite C under mathcal Q_R, first take deterministic H_0=Z^3 and H_1=Z^3 minus C and finite I. DO Section 5 supplies GX3 for these genuine infinite free domains by finite-domain exhaustion; their covariance matrices obey the same Schur bounds. The finite-window gluing proof therefore applies to these actual marginals directly. Averaging it uses the actual exponential estimate just obtained, with m_R. This gives the first line of GX17 with mathcal Q_R and m_R, for every finite I and 0<t<=t_*.

To pass to complete countable output records, let p_R and p_{R,C}^0 denote the two actual laws. Their complete positive density D_C=dp_{R,C}^0/dp_R is the finite-hole reweighting construction DO23. For increasing windows I_n generating all coordinates, the finite marginal likelihood is E_{p_R}[D_C|Y_{I_n}]. Its squared norm is nondecreasing and tends to E_{p_R}D_C^2, allowing infinity before using the bound. This follows from conditional Jensen and almost-sure L1 martingale convergence followed by Fatou; the reverse inequality is conditional Jensen if D_C is in L2, and is automatic if it is not. Thus monotone convergence over the unchanged component law passes the uniform finite-window estimate. Positivity of D_C gives the analogous inverse likelihood under p_{R,C}^0, so the exchanged direction passes as well.

Writing Xi_C(t)=E_{p_R}D_C^2, we have proved
\[
 \boxed{\quad
 \sup_{0<t\le t_*}t^{-2}
 E_{\mathcal Q_R}\{\Xi_C(t)-1\}
 \le C\{t_*e_R+\sqrt{m_R}\}
 \le C\{t_*e_R+\delta_R^{1/4}\}.
 \quad}
 \tag{GX19}
\]
The same estimate holds for E_mathcalQ chi^2(p_R||p_{R,C}^0). In particular the complete actual likelihoods, rather than merely the Gaussian-reference likelihoods, have the required second moments for mathcal Q_R-almost every C. All expectations defining Xi are against the actual original output p_R, not its matched Gaussian reference. All parameters in Xi use original q.

Consequently on any prescribed same-SQ branch with delta_R->0,
\[
 \begin{split}
 &\lim_R\ \sup_{0<t\le t_*}
 t^{-2}E_{\mathcal Q_R}(\Xi_C(t)-1)=0,\\
 &\lim_R\ \limsup_{\Lambda\uparrow\mathbb Z^3}
 \sup_{\substack{0<t\le t_*\\ I\ {\rm finite}}}
 t^{-2}E_{\mathcal Q_{R,\Lambda}}
 \chi^2(p_{\Lambda\setminus C,I,t}\Vert p_{\Lambda,I,t})=0 .
 \end{split}
 \tag{GX20}
\]
Both limits are assertions under the additional delta-vanishing hypothesis. The first line also permits any positive schedule t_R<=t_*; at t=0 the divergences are zero and no division by t^2 is asserted. The outer-box threshold in the second line can depend on the FIXED R. It is not exchanged with the SQ limit. No convergence of the finite-box chi-square values themselves is claimed or needed.

Keeping the full original current record U, the two joint experiments mathcalQ_R(dU)p_R(dY) and mathcalQ_R(dU)p_{R,C(U)}^0(dY) have the same marginal mathcalQ_R. Their joint density ratio is exactly D_{C(U)}(Y). Hence their chi-square divergence is the left expectation in GX19, with no new normalization. This does not identify U with a native record generated by the same sampled spin configuration.

## 7. What this pays, and what it does not pay

The positive-time budget left open in DO and in the general part of PN is now paid at sufficiently small fixed strengths, and uniformly in normalized smaller strengths, under the stated hypothetical Binder-collapse branch. For PN's exterior observation sigma-field, chi-square data processing gives the same bound on the original-law average of Xi_out-1: the exterior density is the actual conditional expectation of D_C under p_R, so conditional Jensen applies. The exterior set may depend on C, since this argument is applied separately for every fixed component before averaging.

Likewise the damped actual likelihood excess used by EH/NW satisfies
\[
 0\le E_{\mathcal Q_R}
   [e^{-tq(C)}(\Xi_C(t)-1)]
 \le E_{\mathcal Q_R}(\Xi_C(t)-1)=o(t^2)
 \quad\hbox{uniformly for }0<t\le t_* .
 \tag{GX21}
\]
Here the o(t^2) notation means precisely that its t^{-2} supremum tends to zero along the specified SQ branch; it is not a claim of a fixed-R third-order Taylor remainder. In finite windows q(C) is replaced by q(C intersect I) as appropriate, and the same upper bound holds.

This route bounds the actual likelihood itself without bounding EH's field-dependent escort production J(t) pointwise or proving a uniform differential inequality for it. Therefore GX21 is not presented as a proof of every stronger sufficient condition previously labelled EH17. GE remains a static theorem; it is used at an intermediate Gaussian likelihood, not incorrectly substituted for a field-dependent covariance.

Native-information lower bounds, plane-screen contraction and the scale-first hard-boundary restoration are still separate questions. Existing native prediction upper comparisons may now use the actual likelihood budget, but their missing positive native gain is not generated by the bound. In particular the complete union component C is not replaced by an individual first-color odd component, and a geometry law conditioned on four-source collision is not substituted for mathcal Q_R. Dividing an o(1) error by an unknown delta_R has not been justified. No lower bound for the R-first native mean, no all-real-scale Binder floor, and no non-Gaussian conformal scaling limit follows here. The original target remains OPEN.

## 8. Exact sources, actual reading scope and roles

The principal new peer input is Ising 3.3.3 work/uniform-genuine-deletion-output-relative-entropy.md at repository commit f93465ecf39d2ed5e3d463e269f907ab161a1e03, under prefix research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/. Its actual Git blob is e34cc6701e6e18b55219bf075871a0b50cd7ff16, 39,292 UTF-8 bytes /491 literal LF, SHA-256 069a4e032f053ccc645590d9f691976014771a0c45785c6b5d9cc0674f69967b. Its actual complete review is work/review-uniform-genuine-deletion-output-relative-entropy.md at that same pin, blob 3d46bcf427e6bd168b8c1707a2580d40ac551551, 29,973 bytes /277 LF, SHA-256 af1898241614a6e0cd2110c3fad5a84147c8d8877911d2b84def4958d12b3f76. Both exact repository paths were freshly fetched and matched; ALL main LF1--491 and review LF1--277 were read during this author continuation. The review's verdict was not substituted for its arguments. Adopted DO inputs are explicitly GX3, original Schur normalization, and DO15/22/23/25 genuine-domain, actual-current and countable-output passages. DO's original relative-entropy theorem alone would not imply GX19.

This unit's GE canonical is work/static-exponential-covariance-deletion-tails.md, actual immutable blob b46d023fd437fdfb7aa6296ef3307d62131252c1, 21,545 bytes /241 LF, SHA-256 2fe9e24b93d681657cb3edd9ac7948951f224e97cd9e1817dfefb68430089f95. Its actual full review is work/review-static-exponential-covariance-deletion-tails.md, blob d2fef7cee9b4be6624a485d0e4cd175a651ff733, 29,384 bytes /174 LF, SHA-256 3fe8b852d28490c8b028721f14ba993dd52b880bea34c4b822335ebb2b976c5d. The current author previously completed that entire nonauthor review and complete final canonical binding. This continuation retains that full reading and freshly reopens the exact static first-moment tail, weighted exponential bound and outer-first paragraphs in GE Sections 2--4. The earlier independent GE review is not counted as an independent review of the present new combination. GE6/11/14 and its actual-law scope, not its separate static ED corollary, are the GE inputs needed here.

The common upstream native-response source, retained from that complete GE review, is peer Ising 3.3.5 work/native-witness-response.md at 25df46635032d00e6cc751fdb62e60e063d8937d, blob 97a40fe3eafd90e7bdf95ca4692b9f19eacfc132, 21,437 bytes /388 LF, SHA-256 70db3638d6a06e1d295a67361f0f2c91f6188d0be76ea154b1253d7961681ee3. Its review path is work/native-witness-review.md, blob ae47ff5ea0ce2ed752f1e1f478031f26c3db62ed, 13,614 bytes /273 LF, SHA-256 a710f792e4d997e56893ede0f670362042dc50cf35a128d68046ca42c1010b47. Both were previously fully read by the current author; they were not freshly read in full again for GX. Their original-law response and same-SQ packet enter through the explicit DO/GE inputs.

The applications to PN/EH use their retained exact definitions. PN canonical work/pure-noise-erasure-and-exterior-likelihood.md is actual 73d129b809a0f8437717aa18c54b08869a47a7c8, 16,610 bytes /163 LF, SHA-256 c09f9bcdf051566ab93702510da83e54db57711f598f560f1f4101b8ed6f643a. Its full final review, independently completed immediately before this continuation, is actual a0903adada3b192b63840979c8a463c6f100e6c1, 26,263 bytes /153 LF, SHA-256 d7c13ccf58f300dc0a0579d1bbabeb1c008058e84dbe5cb281050327db9c590a, actual full readback 2026-10-08 13:37:31 UTC. EH canonical work/true-likelihood-escort-covariance-bridge.md is referenced here by its exact actual immutable object fcadb26f846610e5e80834f49844d4d065aa0119, 22,226 bytes /235 LF, SHA-256 852536c99a5553436a3adb48a046d96752bf670e28d82b39692aeb239f5b2d2e; the mathematical convention is the previously fully reviewed actual escort likelihood. The exact EH path was additionally resolved from its actual original canonical map d7d28d98ac86be181bdcae28b5cccf08b367d084; this was a path/scope lookup, not a new full reading of every map paragraph. Neither PN nor EH is an additional premise of GX5--GX20.

The source-intake request also named peer GR. Its actual main hard-plane-conditional-gaussian-rigidity.md at f93465ecf39d2ed5e3d463e269f907ab161a1e03, blob 6535c13e46e50e1791cef7b128a13776c1a06ea2, 26,165 bytes /324 LF, was read only through LF220 before root prioritized this new bridge; its full review was fetched but not read in this continuation. GR is NOT an input, and this is not a complete GR intake. No source depth is borrowed from another unit's review ledger: the FO/MG/BD/ID underlying manuscripts and their primary bibliographies were not all freshly reopened here. Their DO-adopted statements retain that stated dependency status. The finite Gaussian analytic bridge, including the hypercontractive input, is proved self-contained above; no new external primary theorem is silently assumed.

The author is also an earlier contributor to CK/SMV and an earlier reviewer of EH/PN/GE. Those retained roles do not make this manuscript a nonauthor review. This unit's root contributed the stronger-channel L4 proposal and scope checks; peer-unit authors or their respective agents called root are distinct people/roles and are not conflated with this unit's coordinating investigator. No finite enumeration, simulation, current-count cutoff, new toy model, remote repository mutation or Forum message was used for this proof. At author freeze the complete manuscript is held only in memory; it has not yet been independently reviewed or stored as a new remote object. Existing PN, GE, EH and other frozen manuscripts remain unchanged. This final paragraph records the original author freeze and its proof-specific source scope. The exact raw was subsequently saved as bdb2e4bd1e1c9e66f483182521f382a1a4dd44f7 and fully read back at 2026-10-08 14:12:03 UTC. Its separately actual complete raw-review prefix is 1cc2e05ff282907e7e18b266df252526420e51ec, 31924 B /277 LF, SHA-256 b871d3d60657d7fd7ee0fc02f89c5312e40a180d8a34e972f5ac2c4e447ceb45, read back at 2026-10-08 14:28:34 UTC. Canonical binding and repository path/tree/commit/ref publication are distinct later operations. No later theorem is inserted as a premise of the frozen proof.
