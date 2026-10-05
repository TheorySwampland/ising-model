# Rooted six-point cancellation controls the entire quintic prediction sector

Research date: 2026-10-05. Starting remote main: `38140f7c55e7307d5425a585b1486151257ec463`. Original obligation investigated: O3. Only the existing pro unit is writable. The predecessor, concurrent serial-refinement proof, and earlier qualifications remain unchanged. No original CFT obligation is completed.

The complete degree-at-most-five Gaussian-observation prediction of an unchanged fixed source is controlled on an unconditionally selectable class of critical lattice scales. This is a higher-degree extension of [the cubic spatial theorem](cubic-spatial-threshold.md), not an extension to the entire posterior. The crucial new finite bound selects a root occurrence in a six-point function and removes every Wick-defect contraction incident to that root. After one source is smeared, a minimum-spanning-tree estimate controls the five remaining positions. It avoids the false minimum-over-all-pairings six-cumulant bound explicitly rejected by the cubic note.

The native spatial hypothesis is an all-inner-scale susceptibility bound with `3/4 < a < 3/2`. Such scales exist without a strict upper-growth exponent greater than 3/2. For a convenient fixed choice a=7/5, the entire quintic improvement is at most `C alpha^3 delta_N(f0)^(7/11)` on bounded observation-strength intervals. Every spatial coefficient tensor, including concentrating and model-dependent tensors, is included. There is no independent positive response estimate, source-scale-uniform current meeting bound, full posterior sufficiency, or pure-power limit in this result.

## 1. A root-excluded six-point inequality

Work first in a finite zero-field pair-ferromagnetic Ising model; hidden vertices are retained. Let L be six labelled OCCURRENCES, whose physical spin sites need not be distinct. Write S(L)=E product_(j in L) sigma_j, G_ij=E sigma_i sigma_j, U_4=kappa_4 and U_6=kappa_6. Let W(L) be the sum over the fifteen Gaussian pairings of the six occurrences and put D_4(B)=-U_4(B)>=0 for four occurrences.

The imported sign statement is Shlosman's alternating Ursell sign, here only U_6>=0 and D_4>=0. It is separate from the quarantined CJN coupling derivative. Repetitions can also be reduced to the distinct-label theorem by replacing each occurrence by a separate ferromagnetically locked copy, applying the sign theorem at finite locking strength, and taking the locking limit. This finite-moment limit does not require coupling monotonicity of cumulants.

For any chosen occurrence r in L, finite switching gives the recursive Wick inequality

\[
 S(L)\le\sum_{j\in L\setminus\{r\}}G_{rj}S(L\setminus\{r,j\}). \tag{1}
\]

Here is its short current proof. In the double-current measure with source boundary given by L modulo two and the second source empty, the component containing r contains an even number of labelled occurrences, hence at least one other occurrence. Sum the indicators that r is connected to each of the other five occurrences. The sum is at least one. Switching r and j converts the unnormalized weight of that event to the product of the source weights for {r,j} and L minus those occurrences. Divide by the two empty-source partition functions to obtain (1). This argument retains multiplicities in the labels; r and j at the same site contribute an indicator equal to one and G_rr=1. Disconnected models or a zero source moment are handled by the unnormalized identity, without division by S(L).

The moment-cumulant identity is

\[
 U_6(L)=S(L)-W(L)+\sum_{\{i,j\}\subset L}G_{ij}D_4(L\setminus\{i,j\}). \tag{2}
\]

On replacing each four-point moment in (1) by its Wick sum minus D_4, the Wick sums give W(L) exactly once. Thus W(L)-S(L) is at least the sum of the five D_4 contractions incident to r. Equation (2) proves, for EVERY root occurrence,

\[
 \boxed{0\le U_6(L)\le
 \sum_{\{i,j\}\subset L\setminus\{r\}}
       G_{ij}D_4(L\setminus\{i,j\}).}                    \tag{3}
\]

The sum has ten terms. This is a rooted sum bound, not a bound by the smallest three-pair product. The root may be selected according to the geometry after (3) has been established for every root. The proof uses only ordinary switching, cumulant algebra and the established signs.

For comparison, two correlated signs A,B with E AB=t satisfy U_6(A,A,A,B,B,B)=4t+12t^3. The all-cross pairing product is t^3, so the earlier rejected minimum-pairing extension remains false. The rooted bound (3) includes terms of order t and is compatible with this exact example.

## 2. The finite residual and all-quintic Gram bound

Let I be a finite observed set, sigma its actual marginal, G its covariance, and u an arbitrary real source supported in I. Observe

\[
 Y=\sqrt{s}\,\sigma+Z,\quad Z\sim N(0,I),\quad
 R=I+sG,\quad v=R^{-1}u,\qquad s\ge0.                   \tag{4}
\]

The ORIGINAL target is M_u=u^T sigma. Its optimal linear predictor is ell(Y)=sqrt(s)(Gv)^T Y. Write P_d for orthogonal projection onto all real polynomials of total degree at most d in ALL observed coordinates and define

\[
 \Gamma_5(u;s)=\|P_5M_u-P_1M_u\|_2^2.                  \tag{5}
\]

Global spin/noise inversion makes only odd polynomials relevant. Coefficients can have arbitrary signs, depend on the model and use every repeated index. No bound on their spatial concentration or rank is imposed.

For any polynomial P of degree at most five the exact identity is

\[
 E[(M_u-\ell(Y))P(Y)]
 =\frac{s^{3/2}}{3!}\,\kappa_4(M_v,\sigma^{\otimes3}):E D^3P(Y)
  +\frac{s^{5/2}}{5!}\,\kappa_6(M_v,\sigma^{\otimes5}):E D^5P(Y).
                                                               \tag{6}
\]

To verify it without incorrectly treating the residual as independent of Z, let K(z)=log E exp(z dot sigma), as a germ near zero. Directly,

\[
 \frac{E[(M_u-\ell(Y))e^{z\cdot Y}]}{E e^{z\cdot Y}}
 =v\cdot\nabla K(\sqrt{s}z)-\sqrt{s}(Gv)\cdot z.        \tag{7}
\]

The linear terms cancel, and the degree-three and degree-five coefficients give (6) by the finite moment-cumulant convolution. This is a finite coefficient identity, not a convergent all-degree expansion at arbitrary z. The original target has NOT been replaced by M_v; v occurs in its residual correlations.

The inherited polynomial/noise lemma from [polynomial-cumulant-hierarchy.md](polynomial-cumulant-hierarchy.md), Section 1, is reconstructed here. Conditional on sigma, the terminating Gaussian Hermite expansion gives

\[
 \operatorname{Var}_Z P(\sqrt{s}\sigma+Z)
 =\sum_{k=1}^5\frac1{k!}\|E_Z D^kP(\sqrt{s}\sigma+Z)\|_F^2.
\]

Total variance and Jensen imply Var P(Y)>=sum_(k=1)^5 ||E D^kP(Y)||_F^2/k!. Apply Cauchy--Schwarz to the two terms of (6) and use the variational characterization of projection on the polynomials orthogonal to the linear space. This proves

\[
 \boxed{0\le\Gamma_5(u;s)\le
 \frac{s^3}{6}\|\kappa_4(M_v,\sigma^{\otimes3})\|_F^2
 +\frac{s^5}{120}\|\kappa_6(M_v,\sigma^{\otimes5})\|_F^2.} \tag{8}
\]

Frobenius norms here sum ORDERED indices, including repetitions. Equivalently, a multiset of size k has denominator product_i m_i! after combining equal entries. Equation (8) is a simultaneous projection bound, not a sum of separate monomial regression performances. Gaussian convolution makes every nonzero polynomial Gram matrix positive definite. All finite quantities pass to the infinite critical free state by free-box exhaustion at fixed supports; the finite Gaussian moment formulas involve only finitely many bounded spin moments.

## 3. A five-point spatial envelope using a minimum spanning tree

From now on G and chi_N refer to the specified INFINITE-VOLUME critical nearest-neighbour FREE state on Z^3. Fix a cube D=[-R,R)^3 with integer R and I_N=ND intersect Z^3. On an unbounded set of scales suppose

\[
 \frac{\chi_r}{\chi_N}\le K_0(r/N)^a
 \quad(1\le r\le N,\ r\text{ integer}),\qquad
             \frac34<a<\frac32.                       \tag{9}
\]

Every inner scale is required. The source shape b_N on I_N may be signed, but ||b_N||_infinity<=B uniformly. For five observation positions define the step tensor

\[
 T_{5,N}(x_1,\ldots,x_5)=\frac{N^6}{\chi_N^3}
 \kappa_6(M_{b_N},\sigma_{\lfloor Nx_1\rfloor},\ldots,
                           \sigma_{\lfloor Nx_5\rfloor}). \tag{10}
\]

MMS averaging and fixed-factor susceptibility comparison give the already established envelope

\[
 k_N(x,y)=\frac{N^3}{\chi_N}G(\lfloor Nx\rfloor-\lfloor Ny\rfloor)
 \le C(|x-y|_\infty+N^{-1})^{a-3}\le C|x-y|_\infty^{a-3},\qquad
 (G|b_N|)_i\le C B\chi_N.                              \tag{11}
\]

It includes the diagonal grid cells; chi_N>=N^a/K_0 follows from (9) at r=1. The final bound in (11) is understood almost everywhere and can be infinite on the actual continuum diagonal. Nothing is removed from the step kernel.

For five continuum positions, take a minimum spanning tree (MST) of the complete graph of their maximum-norm distances. Order its four edge lengths as l_1<=l_2<=l_3<=l_4. At ties use any deterministic choice. The zero-distance exceptional sets have Lebesgue measure zero. Put beta=3-a, so 3/2<beta<9/4.

**Geometric estimate.**

\[
 \boxed{|T_{5,N}(x_1,\ldots,x_5)|
                  \le C(l_2l_3)^{-\beta}.}             \tag{12}
\]

Choose as root r in (3) an endpoint of a globally closest pair among the five observation positions. Once r is removed, every remaining pair has distance at least l_2. Indeed an additional edge shorter than l_2, different from that closest edge, would already give rank two in Kruskal's forest below l_2. Every triple, whether it includes r or not, has diameter at least l_2. For a disjoint pair and triple covering the five positions, the larger of pair distance and triple diameter is at least l_3: otherwise they provide three independent short edges before Kruskal's third merge.

Smear the target occurrence in (3) with |b_N|. There are two types of terms. A pairing of two observation occurrences not including r gives their G factor times a source-smoothed D_4 on the other three. The three equivalent current pairings give

\[
 |\kappa_4(M_b,\sigma_i,\sigma_j,\sigma_k)|
 \le2\min\{(G|b|)_iG_{jk},(G|b|)_jG_{ik},(G|b|)_kG_{ij}\}.
                                                               \tag{13}
\]

Its singularity is bounded by the triple diameter. The preceding geometric observations imply that the product of the pair distance and this diameter is at least l_2l_3. Thus every term of this type obeys (12), with exact normalizing powers from (10)--(11).

For a term pairing the target occurrence with an observation j, smearing gives (G|b|)_j times D_4 on four observation points. On any four points there is a perfect matching whose PRODUCT of pair distances is at least l_2l_3. To see this, let b_1<=b_2<=b_3 be their own MST lengths. Kruskal rank comparison gives b_2>=l_2 and b_3>=l_3. Remove an edge of length b_3. In a 2+2 split, two cross pairs have distances at least b_3. In a 1+3 split, choose two vertices of the triple separated across its largest remaining MST edge b_2, and pair its third vertex with the singleton at distance at least b_3. The MST cut property proves each distance bound. The minimum over the three current pairings of D_4 therefore obeys (12) for this type as well. At most ten terms occur; their fixed count enters C. This proves the estimate without treating U_6 as a minimum of pairing products.

## 4. The short-distance integral and its fourth-defect mass

Fix a nonzero nonnegative smooth compact test f_0. Choose one fixed smooth positive f_1>=1 on D. The earlier absolute fourth-defect norm and finite translation covers give D(f_1(./N))<=C D(f_0(./N)), where D(w)=-kappa_4(M_w). Source variance comparison gives V_N(f_0)<=C N^3 chi_N. These are the source dependencies from [defect-norm-spatial-converse.md](defect-norm-spatial-converse.md), Sections 1--2; neither its HS compactness nor its full posterior theorem is used.

The Lee--Yang product for the bounded positive source M_{f_1} is

\[
 E e^{zM_{f_1}}=e^{bz^2}\prod_j(1+c_jz^2),\quad c_j>0.
\]

Taking coefficients, D=12 sum c_j^2 and kappa_6=240 sum c_j^3, hence

\[
 0\le\kappa_6(M_{f_1})\le\frac{10}{\sqrt3}D(f_1)^{3/2}. \tag{14}
\]

This elementary consequence of Newman--Wu Proposition 13 was already available in the scalar calibration; it is restated to avoid using its full posterior theorem. Entrywise U_6>=0, |b_N|<=B f_1 and (14) show, with the ACTUAL step-cell volumes,

\[
 \|T_{5,N}\|_1\le
 \frac{B\kappa_6(M_{f_1(./N)})}{N^9\chi_N^3}
 \le C\delta_N(f_0)^{3/2}.                             \tag{15}
\]

Here delta_N(f_0)=D(f_0(./N))/(2V_N(f_0)^2) lies in [0,1]. Signs are needed before taking the source absolute value; scalar Lee--Yang positivity alone would not supply entrywise U_6 positivity.

For completeness, integrate (12) by covering configurations with the finitely many labelled MST choices and the finitely many edge orderings. Root a chosen tree at one vertex; its four edge displacement vectors give a linear change of variables of determinant one. Dropping all constraints except 0<r_1<=r_2<=r_3<=r_4<=C_D bounds the volume element by a constant times product_i r_i^2 dr_i, times the bounded root volume. On l_2<=epsilon the integral of the squared envelope is at most

\[
 C\int_0^\varepsilon r_2^{5-2\beta}
      \int_{r_2}^{C_D}r_3^{2-2\beta}\,dr_3\,dr_2
 \le C\int_0^\varepsilon r_2^{8-4\beta}\,dr_2
 =C'\varepsilon^{4a-3}.                                \tag{16}
\]

The integrations over r_1 and r_4 were done first. Strict beta>3/2 and beta<9/4 justify both inequalities. On l_2>epsilon, l_3>=l_2 gives one factor of |T|<=C epsilon^{-2 beta}; use (15) for the other factor. Thus

\[
 \|T_{5,N}\|_2^2\le C[
   \varepsilon^{4a-3}+\varepsilon^{2a-6}\delta_N(f_0)^{3/2}].
\]

Balance at epsilon=delta^(3/[2(2a+3)]), with a fixed upper cap absorbed into C. If delta=0, (15) gives T=0 directly. Therefore

\[
 \boxed{\|T_{5,N}\|_2^2\le
 C\delta_N(f_0)^{\theta_5},\qquad
 \theta_5=\frac{3(4a-3)}{2(2a+3)}.}                     \tag{17}
\]

Every repeated-label cell is included. This estimate does not say that k_N is square integrable uniformly: its diagonal integral may still diverge at these exponents. The threshold a>3/4 belongs to THIS MST envelope argument, not a proved necessity for Ising six-point functions. At a=3/4 the envelope squared has a logarithmically divergent sector where four points approach one another and the fifth stays separated, so endpoint substitution into (16) is not valid.

## 5. Uniform control of the unchanged source's resolvent

Let f be any fixed real compact smooth source supported in D, and put

\[
 b_{N,\alpha}=(I+\alpha G_{I_N}/\chi_N)^{-1}f(./N).
                                                               \tag{18}
\]

Its inverse is not assumed entrywise nonnegative. Identify vectors with step functions. K_N=G_{I_N}/chi_N is positive self-adjoint on L2 and has a uniformly bounded row norm by (11). Its kernel is dominated by convolution with g(x)=C |x|_infinity^{-beta} 1_(|x|<=4R). Because a>3/4, g is in L^(4/3), and Young gives ||g*g||_2<=||g||_(4/3)^2. Consequently ||K_N^2||_(2->infinity) is uniformly bounded. The exact two-step resolvent identity

\[
 (I+\alpha K_N)^{-1}f_N=f_N-\alpha K_Nf_N
            +\alpha^2 K_N^2(I+\alpha K_N)^{-1}f_N       \tag{19}
\]

combined with ||(I+alpha K_N)^-1||_(2->2)<=1 proves

\[
 \sup_{N,\,0\le\alpha\le T}\|b_{N,\alpha}\|_\infty<\infty. \tag{20}
\]

This is the earlier cubic resolvent bootstrap specialized to two powers; no small-alpha series or infinite covariance inverse is needed. Constants depend on fixed T and deteriorate as a decreases to 3/4.

## 6. The quintic theorem on unconditionally selectable critical scales

Keep the original susceptibility-normalized target X_N(f)=M_{f(./N)}/sqrt(N^3 chi_N), and observe all sigma_i in I_N through independent Gaussian noises at s=alpha/chi_N. Let Gamma_(5,N)(f,alpha) be its entire degree-at-most-five improvement over its own best linear predictor. Apply (8) with v=b_(N,alpha)/sqrt(N^3 chi_N). Normalization gives exactly

\[
 s^5\sum_{I_N^5}|\kappa_6(M_v,\sigma_{i_1},\ldots,\sigma_{i_5})|^2
             =\alpha^5\|T_{5,N}\|_2^2.                 \tag{21}
\]

For the cubic tensor, the previous three-pair-diameter proof gives the corresponding alpha^3 norm squared bounded by C alpha^3 delta^theta_3, where theta_3=2a/(a+3). Its assumptions (9) and (20) hold here. That proof's L1/near-diagonal argument is a dependency, not a new result. Equations (8), (17) and (21) prove

\[
 \boxed{\Gamma_{5,N}(f,\alpha)\le
 C[\alpha^3\delta_N(f_0)^{2a/(a+3)}
    +\alpha^5\delta_N(f_0)^{3(4a-3)/(2(2a+3))}],\quad 0\le\alpha\le T.}
                                                               \tag{22}
\]

No covariance limit, Gaussian branch, small-defect assumption, rank restriction or spatial coefficient cutoff enters (22). For a=7/5, the two powers are 7/11 and 39/58. Since delta<=1 and alpha<=T,

\[
 \boxed{\Gamma_{5,N}(f,\alpha)\le
 C_T\alpha^3\delta_N(f_0)^{7/11}.}                     \tag{23}
\]

The selected scales exist in the actual model. Critical bubble divergence and MMS imply rho=limsup log chi_n/log n>=3/2: otherwise the MMS bound G(z)<=C chi_(c|z|)/(1+|z|)^3 would make sum G(z)^2 finite. Fix 3/4<a<3/2 and b>2. The already established two-power selector maximizes chi_n/[n^a+T_j^(a-b)n^b], with reference T_j chosen so that chi_(T_j)/T_j^a becomes arbitrarily large. Infrared chi_n<=C n^2 guarantees attainment and makes the maximizing scales escape to infinity. Maximality implies chi_r/chi_N<=(r/N)^a for all r<=N. Thus (9) holds with K_0=1 on an unbounded selected sequence, including when rho=3/2 exactly. The selector, MMS and bubble implication are inherited and have not become an all-scale or strict-exponent assertion.

In particular there is an unconditionally existing critical sequence on which a small defect for ONE fixed positive test makes every spatial quintic predictor of every unchanged fixed smooth source ineffective beyond linear prediction. Conversely Gamma_5>=epsilon at a fixed positive alpha on this sequence forces delta>=(epsilon/(C_T alpha^3))^(11/7), using a=7/5. No numerical constant or independent positive epsilon is supplied. Taking fixed a closer to 3/2 allows a defect power approaching 2/3 from below; neither the constants nor the selected sequence are uniform in that limit.

## 7. Scope, checks, and research decision

Gamma_3<=Gamma_5<=the full nonlinear posterior advantage. An upper bound on Gamma_5 does NOT upper-bound the last quantity. The output sigma algebra generated by linear coordinates is already the full record, whereas linear combinations of degree-at-most-five polynomials are a genuinely restricted approximation space. Arbitrary output-dependent polynomial coefficients are not allowed. Degree seven and a uniform degree tail remain unproved. The tree-chain mesoscopic calibration remains valid; it does not satisfy the native spatial estimates used here.

The fixed-factor source-average comparison A<=2delta was explored but neither proved nor refuted in this batch. The concurrent serial-refinement proof is preserved; its exact representation change does not provide a physical current lower bound. The pending fixed-source compensation-localization material is restored separately, with its fixed-source/outer-volume restriction intact. Neither this restoration nor the quintic upper estimate completes O3. The other original obligations of pure-power normalization, full-limit uniqueness and special conformal covariance remain open.

The new checker evaluates six-cumulants both by moment partitions and by the four-defect identity; tests the rooted recursive Wick inequality including repeated occurrences; verifies full noisy quintic Gram matrices and the residual's finite generating formula; and checks MST rank/matching inequalities and exponent algebra. All sign decisions use exact rational arithmetic. General lattice and spatial conclusions rest on the written argument and the primary sources, not numerical fits or finite examples. The imported Shlosman sign is identified separately from CJN monotonicity. No independent-agent, proof-assistant or literature-priority certification is claimed.
