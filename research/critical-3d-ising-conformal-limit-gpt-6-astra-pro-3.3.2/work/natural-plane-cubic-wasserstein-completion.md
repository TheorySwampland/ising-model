# Natural-plane cubic Wasserstein completion

Research date: 2026-10-08 UTC. Unit Ising 3.3.2. Authors: frontier_intake and this unit's coordinating investigator root. Root proposed combining the newly published peer VPR law theorem with TQ/MP, supplied the cubic finite-difference tail estimate, and proposed checking the full Gaussian profile extension. Frontier_intake independently reconstructed these steps, checked the exact source and operator interfaces, and wrote this manuscript. This is author work requiring a complete nonauthor review. Earlier reviews of TQ and MS by frontier_intake are disclosed antecedent roles, not an independent review of the present combination. The root named inside peer333's VPR is that unit's separate contributor. The canonical links the [complete nonauthor review](review-natural-plane-cubic-wasserstein-completion.md), which found no required mathematical, normalization or scope correction. Author-freeze statements in this paragraph are historical; the review and subsequent immutable-object preservation are separate later acts.

We complete the third-moment endpoint for one naturally calibrated plane occupation variable under the original ordered pair-source-plus-vacuum law. The new inputs are used in their actual order: peer333 VPR supplies the moving scalar law, and our TQ/MP supply the compact-profile third correction. We additionally give the full proof extending that three-query correction to the specific full Gaussian plane profile. A cubic finite difference gives an explicit tail estimate without a higher-than-third moment of the actual occupation. It follows that the actual scalar law approaches its moving spectral exponential mixture in W_3, and its cubes are uniformly integrable, on a hypothetical branch of the same SQ on which the original defect tends to zero.

No frozen TQ, MP, VPR or earlier manuscript is changed. The general weak-convergence-plus-matching-moment principle is elementary and was already used in our bulk MS; its natural-plane premises are paid here by VPR and the complete third identity, not by assuming a bounded bulk-relative precision. No positive native or Binder floor, hard-plane recovery, full field law or solution of the original conformal-limit problem is claimed.

## 1. Exact law, admissible profiles and conclusion

Retain the critical nearest-neighbor zero-field free Ising state on Z^3 and precisely the existing SQ integer scale list used by QT, NP, TQ, MP and VPR. Write G for its covariance and
\[
 w_R(x)=e^{-|x|_2^2/(2R^2)},\quad X_R=\sum_xw_R(x)\sigma_x,\quad
 V_R=EX_R^2,\quad \lambda_R=\sum_xw_R(x)G(0,x),\quad
 F_R=G w_R,\quad \delta_R=-\frac{\kappa_4(X_R)}{2V_R^2}\in[0,1].
 \tag{VW1}
\]
The inherited same-SQ estimates are V_R comparable to R^3 lambda_R, cR^(3/2)<=lambda_R<=CR^2, F_R(i)<=lambda_R, and G(i,j)<=C(lambda_R/R^3)K_R(i,j), where K_R(i,j)=max{1,[R/(1+|i-j|_infinity)]^(3/2)}. They are existing hypotheses/results of the cited source chain, not newly proved bounds at every real radius.

Fix the coordinate plane P={0} times Z^2. The profile zeta is either one fixed nonzero nonnegative member of C_c^infinity(R^2), or exactly zeta(z)=exp(-|z|_2^2/2). For i on P put zeta_R(i)=zeta(i_parallel/R), extend it by zero off P, and keep the original natural normalization
\[
 W_R^\zeta=\sum_{i\in P}\zeta_R(i)\asymp_\zeta R^2,\qquad
 \lambda_R^\zeta=\|\sqrt{\zeta_R}G_P\sqrt{\zeta_R}\|
                 \asymp_\zeta\lambda_R/R,\qquad
 q_R(i)=\frac{\zeta_R(i)}{\lambda_R^\zeta},\quad
 K_{\rm pl}=\sqrt q\,G\sqrt q,\quad \|K_{\rm pl}\|=1 .
 \tag{VW2}
\]
This calibration for both profiles is the precise NP input, with QT and its stated Gaussian-profile ancestors credited there. The norm is positive on a scale tail. At fixed R, Q_R^tot=sum_i q_R(i)<infinity. Compact zeta gives finitely many positive-rate sites; the specified Gaussian observes all of P. No profile varies with R, and no arbitrary nonnegative Schwartz extension is asserted.

The symbol mathcal Q_R below denotes the original current probability, not the deterministic total rate Q_R^tot. It chooses ordered physical endpoints a,b with density w_R(a)w_R(b)G(a,b)/V_R, then an original current with sources a triangle b and an independent original vacuum current. C is their complete marked positive-union component. For a=b the physical root remains, including a possible singleton. Zero-correlation sectors have zero weight. The existing complete-record construction makes C finite almost surely and passes the summable source mixture from finite free boxes. Define
\[
 M_R(C)=\sum_{i\in C}q_R(i),\qquad
 \eta_R=\mathcal L_{\mathcal Q_R}(M_R).
 \tag{VW3}
\]
There is no collision conditioning, plane-source replacement, escort or first-color-native substitution. Repeated queries are retained in every sum. At each fixed R, 0<=M_R<=Q_R^tot.

Let nu_R be the probability on [0,1] constructed in Section 2 from the original bulk source and this natural plane operator. On an auxiliary probability space only, take Lambda_R of law nu_R and an independent E_0 of law Exp(1), and put Y_R=Lambda_R E_0, rho_R=law(Y_R). This auxiliary sampling does not change mathcal Q_R.

**Theorem.** Constants may depend on the one fixed admitted profile and the retained SQ constants. On its scale tail,
\[
 \left|E_{\mathcal Q_R}M_R^3-
                 6\int_{[0,1]}\ell^3\,\nu_R(d\ell)\right|
       \le C_\zeta\delta_R^{1/72}.
 \tag{VW4}
\]
There are K_0>=1 and C_zeta<infinity such that, for every K>=K_0 on that same tail,
\[
 E_{\mathcal Q_R}[M_R^3\,1_{\{M_R>K\}}]
 \le C_\zeta\left(\delta_R^{1/72}+\frac1K
                                  +K\delta_R^{1/68}\right).
 \tag{VW5}
\]
At delta_R=0 both positive powers are zero; no negative power is used in this statement. In particular, for 0<delta_R<=1 and K_R=K_0 delta_R^(-1/136), the left side is at most C_zeta delta_R^(1/136). This is a tail budget at that growing cutoff, not a claimed rate for W_3.

For any chosen branch R_n tending to infinity inside this calibrated tail of exactly the same SQ, **if** delta_(R_n) tends to zero, then
\[
 W_3(\eta_{R_n},\rho_{R_n})\longrightarrow0,\qquad
 \lim_{K\to\infty}\sup_n
 E_{\mathcal Q_{R_n}}[M_{R_n}^3\,1_{\{M_{R_n}>K\}}]=0 .
 \tag{VW6}
\]
Here W_3(mu,nu) is the infimum over couplings of (E|U-V|^3)^(1/3). Every finite initial part of the branch is harmless since each fixed-scale M is bounded. The statement is a moving-law comparison on the entire chosen branch, not existence or uniqueness of a limit of nu_R. An atom nu_R({0}) or a zero atom in its subsequential limit is allowed. No existence of a defect-zero branch is asserted.

## 2. The source spectral probability is exactly the same one

We reconstruct the operator interface so that the deterministic chain in VW4 cannot be confused with a plane trace spectral measure. At fixed R introduce bulk coordinates only for this calculation:
\[
 q_b(i)=w_R(i)/\lambda_R,\quad K_b=\sqrt{q_b}G\sqrt{q_b},
 \quad u_i=\sqrt{\lambda_R w_R(i)},\quad v=K_b^{1/2}u,
 \quad D=\operatorname{diag}(q_i/q_b(i)),\quad
 A=\sqrt D\,K_b^{1/2},\quad B=A^*A .
 \tag{VW7}
\]
Schur with weight sqrt(w_R), using F_R<=lambda_R, gives 0<=K_b<=I; the operator is defined by its positive quadratic form and fixed-scale summability. The vector u lies in ell2, and ||v||^2=u^*K_bu=V_R>0. The diagonal D is bounded at this fixed R for either admitted profile, but its bound grows as O_zeta(R); it is not a uniform bounded-bulk-multiplier hypothesis. Off P it is zero. Direct multiplication, without commuting any factors, gives AA^*=K_pl, ||B||=||K_pl||=1 and Av=sqrt(q)F_R=:h.

Define nu_R as the spectral measure of B against v divided by V_R. Then
\[
 \nu_R([0,1])=1,\qquad
 H_R(t)=\frac{\langle v,(I+tB)^{-1}v\rangle}{V_R}
        =\int_{[0,1]}\frac{\nu_R(d\ell)}{1+t\ell},\qquad
 \int\ell^k\,\nu_R(d\ell)=
       \frac{\langle h,K_{\rm pl}^{\,k-1}h\rangle}{V_R}
       \quad(k\ge1).
 \tag{VW8}
\]
Indeed B^k=A^*(AA^*)^(k-1)A. The last equality therefore holds even if B has a kernel. In particular
\[
 \int\ell^3\,\nu_R(d\ell)
  =\frac{F_R^{\mathsf T}D_qG D_qG D_qF_R}{V_R}
  =\frac{\Phi_{3,R}}{V_R},\qquad
 E Y_R^j=j!\int\ell^j\,\nu_R(d\ell)\le j!
       \quad(j\text{ a nonnegative integer}).
 \tag{VW9}
\]
This is VPR31's probability and exactly the chain used by TQ/MP. For an actual fresh original spin/noise experiment Y_i(t)=sqrt(tq_i)sigma_i+Z_i, H_R(t) is its normalized best linear residual; no Gaussian spin prior is assumed in that identity. The exponential variable E_0 in rho_R is a separate comparison construction.

The adopted VPR5, VPR33 and VPR35 say, with L_R(t)=E_mathcalQ_R exp(-tM_R), that for some fixed t_zeta>0
\[
 0\le H_R(t)-L_R(t)\le C_\zeta t^2\delta_R^{1/68}
       \quad(0\le t\le t_\zeta),\qquad
 W_2(\eta_{R_n},\rho_{R_n})\longrightarrow0
       \quad\text{if }\delta_{R_n}\to0 .
 \tag{VW10}
\]
Both profiles in VW2 are within VPR. We need only its small-time inequality and weak-law consequence; its stronger fixed-compact-time actual-output TV conclusion is retained as credited input, not reproved or upgraded here. Its actual-output denominator is the original Ising output; the deleted coordinates have zero signal and genuine complement spins. The identity H-L=(linear-minus-nonlinear residual)+E_mathcalQ[e^(-tM) chi-square(P_C||P_0)] is used in VPR with its survival factor, not replaced by a Gaussian-reference chi-square. VPR's published banner explicitly corrects its raw FP16 citation to FP18 and the first/two-visit references to FP21–22; we adopt that visible correction, not the mistaken label.

For clarity about the genuine new VPR premise, its finite proof uses true double-vacuum deletion kernels, the exact identity E_z^00[(Delta_z F_a(i))^2]=V_a E_mathcalQ_a[(Delta_CG(i,z))^2], an auxiliary positive source w_R+B R zeta_R 1_P, and the unnormalized bound V_(a,H) E_mathcalQ_(a,H) Gamma_H<=C V_R delta_R^(1/68) uniformly in every genuine descendant H. Signed linear-prediction coefficients are dominated by that source at small t; exact quadratic reoptimization and the positive deletion semigroup then pay H-L. Local V_(a,H) is not bounded below or silently cancelled after an inequality. Its fixed-R likelihood martingale has an R-dependent L2 bound before the scale limit. These actual-law steps, fully read in VPR and its review, distinguish VW10 from a Gaussian-reference or three-Taylor-coefficient statement.

## 3. The three-query estimate also holds for the full Gaussian profile

The compact-profile estimate in this section is the existing TQ5, not a new claim of priority. The point here is to check and prove its extension to the second admitted profile without changing TQ's frozen compact statement or invoking uniform constants for arbitrary compact cutoffs. All fields in this section belong to the same original spin law. Put Z_R=X_R/sqrt(V_R), T_R^m=(R/sqrt(V_R))sum_z zeta(z/R)sigma_(m,z), and T_R=T_R^0. QT5–6 and QT24, as explicitly adopted for both profiles in NP17–19, give
\[
 \|T_R^m-T_R^0\|_2\le C_\zeta(|m|/R)^{1/4},\qquad
 \sup_m\|T_R^m\|_6+\|Z_R\|_6\le C_\zeta,\qquad
 \sup_{z\in\mathbb R^2}\zeta(z)e^{|z|^2/2}<\infty .
 \tag{VW11}
\]
The last supremum is finite for a fixed compact profile and equals one for the full Gaussian. QT's increment is proved for all Schwartz tests, retaining their overlap at large tangential distances. Its sixth-moment bound uses a positive coefficient envelope; no signed small-variance moment shortcut is used.

For any integer 0<=m_0<=R, average exactly over the 2m_0+1 parallel planes and write T_bar for this field. Its L6 norm is bounded, ||T_bar-T_R||2<=C(m_0/R)^(1/4), and its spin coefficients, relative to 1/sqrt(V_R), obey
\[
 0\le\frac{R}{2m_0+1}1_{\{|x_1|\le m_0\}}\zeta(x_\parallel/R)
      \le B_{R,m_0}w_R(x),\qquad
 B_{R,m_0}\le C_\zeta R/(m_0+1).
 \tag{VW12}
\]
This is the exact NP19 bound: the inverse normal Gaussian is at most exp(1/2), and the tangential ratio is bounded by VW11. It holds on the full lattice, not just inside a compact support. At m_0=0 the average equals T_R exactly.

Entrywise nonnegativity of the negative labelled fourth cumulant, with repetitions included, allows comparison of THREE averaged slots against the unchanged bulk slot. Expanding the change back to T_R one slot at a time, and using the centered fourth-cumulant formula with Holder exponents 2,6,6,6, yields
\[
 \begin{split}
 0\le\eta_{3,R}:=-\kappa_4(Z_R,T_R,T_R,T_R)
 &\le C_\zeta\inf_{m_0\in\{0,\ldots,R\}}\left\{\delta_R[R/(m_0+1)]^3
                            +(m_0/R)^{1/4}\right\}\\
 &\le C_\zeta\delta_R^{1/13}.
 \end{split}
 \tag{VW13}
\]
In detail the averaged cumulant is at most B_(R,m_0)^3[-kappa_4(Z_R)]=2B_(R,m_0)^3 delta_R. Each of the three return differences has one L2-small factor and three uniformly L6-bounded factors; the covariance products in the cumulant use Cauchy--Schwarz. For 0<delta_R<=1 choose m_0=floor(R delta_R^(4/13)). Then m_0+1>=R delta_R^(4/13), and both displayed errors have the asserted power. If m_0=0 the return error is exactly zero. If delta_R=0 use m_0=0 and the nonnegative coefficient comparison directly. All sums are absolutely convergent at fixed R for the full Gaussian profile, so coefficient cutoffs justify each multilinear expansion. This is a source-coefficient argument, not a new coupling monotonicity theorem.

Put U_R(i,j,k)=-kappa_4(X_R,sigma_i,sigma_j,sigma_k), mu_i=zeta_R(i)/W_R^zeta, and b_R=R^3 U_R/lambda_R^2 on the plane triple. DE18/TE's existing fourth-current minimum and the SQ covariance envelope give
\[
 \begin{split}
 0\le b_R(i,j,k)&\le C\min\{K_R(i,j),K_R(i,k),K_R(j,k)\},\\
 \int b_R\,d\mu^{\otimes3}
 &=\frac{V_R^2}{\lambda_R^2(W_R^\zeta)^3}\eta_{3,R}
       \le C_\zeta\delta_R^{1/13},\\
 \mu^{\otimes3}\{b_R>s\}&\le C_\zeta\min(1,s^{-8/3}).
 \end{split}
 \tag{VW14}
\]
Here mu is a deterministic probability, with maximal atom at most C_zeta R^(-2) for both profiles. For s above a fixed constant, fix i. The event forces both j and k into a plane ball satisfying 1+distance<CR s^(-2/3). If its radius is at most one it is empty; otherwise the count is at most CR^2s^(-4/3) for each coordinate. The two maximal-atom factors and then sum_i mu_i prove the tail, irrespective of the support's diameter. Every coincident triple is counted. The product probability in this argument is not independence of current events.

For a nonnegative b with this tail and mean m, the exact tail integration including its boundary term gives int b^2<=L m+C L^(-2/3) for L>=1. Choose L=m^(-3/5) when 0<m<=1. The zero case is direct by nonnegativity, and m>1 is handled by the uniformly bounded second moment of this weak tail. Therefore
\[
 J_{3,R}:=\frac1{6V_R}\sum_{i,j,k}q_iq_jq_k U_R(i,j,k)^2
   =\frac{\lambda_R^4(W_R^\zeta)^3}
           {6V_R R^6(\lambda_R^\zeta)^3}
                    \int b_R^2\,d\mu^{\otimes3}
   \le C_\zeta\delta_R^{2/65}.
 \tag{VW15}
\]
The prefactor is bounded on the original SQ; its exact six and powers are retained. For the Gaussian profile all three sums are countable, but nonnegative summability is legitimate: at fixed R, U_R<=4sum_x w_R(x) from the fourth-cumulant formula and bounded spins, and sum q<infinity. This also bounds the triple tails before a free-volume limit. No new scale subsequence or a moment of the actual M above three has been assumed.

## 4. Completing the actual third moment under the same law

Define the genuine deleted covariance G^C with zero extension on C, Delta_C=G-G^C, B_C=sqrt(q)Delta_Csqrt(q), Gamma_C=Tr(B_C^2), and L_C=Tr(B_C^2K_pl). The difference Delta_C is entrywise nonnegative but need not be positive semidefinite. Since B_C is symmetric and 0<=K_pl<=I, its square is positive and 0<=L_C<=Gamma_C.

The credited full general-rate DE5 identity and its complete-source passage are
\[
 E_{\mathcal Q_R}M_R^3+3E_{\mathcal Q_R}(M_R\Gamma_C)
            +6E_{\mathcal Q_R}L_C
       =6\Phi_{3,R}/V_R+6J_{3,R}.
 \tag{VW16}
\]
It retains all ordered repetitions and the original endpoint denominator. This is the original finite coefficient/marked-current identity, not differentiation of a scale limit or a presumed pure three-chain bound.

MP15 already proves E_mathcalQ(M Gamma)<=C_zeta delta_R^(1/72) for BOTH admitted profiles. NP1 supplies E_mathcalQ Gamma<=C_zeta delta_R^(1/36) for both. Combining these existing inequalities with VW15 and VW9 gives
\[
 \begin{split}
 |E_{\mathcal Q_R}M_R^3-EY_R^3|
 &\le6J_{3,R}+3E_{\mathcal Q_R}(M_R\Gamma_C)
                    +6E_{\mathcal Q_R}\Gamma_C\\
 &\le C_\zeta\delta_R^{1/72}.
 \end{split}
 \tag{VW17}
\]
For 0<=delta<=1 the other two powers, 2/65 and 1/36, are at least 1/72. This proves VW4. Compact-profile VW17 is exactly MP19. For the full Gaussian profile the additional input is the explicit proof VW11–VW15 above; it is not silently included in frozen MP Section 6. The signed third-moment difference need not have either sign.

All identities are actual infinite-model identities at each fixed R before R varies. One can begin in a finite free graph with its true V_(R,H), a summable-source cutoff and a finite observer, retain the infinite-state q as a deterministic array, and pass the source/outer limits using the adopted full marked-current record convergence and genuine-complement spin convergence. At fixed R the deterministic bounds M<=Q_R^tot, Gamma<=(Q_R^tot)^2, L_C<=(Q_R^tot)^3 and |U_R|<=4sum w_R control the required products and ordered triple sums. For the Gaussian observer, restore its countable q by deterministic ell1 tails after the fixed-R actual law is constructed; in finite boxes the relevant partial sums have the same bounds and unchanged normalization. Nonnegative expansions and the trace bound above pass VW16. The source normalizer tends to V_R>0. No R-uniform outer threshold, new infinite exterior conditioning, or renormalization after deletion is used. These are the existing DE/MP/VPR completion interfaces, made explicit here for the added Gaussian third correction.

## 5. A quantitative cubic tail from three Laplace values

Write e_R=delta_R^(1/68), r_R=delta_R^(1/72), and define for s>0 the bounded nonnegative function g_s(x)=((1-exp(-sx))/s)^3 on x>=0. Since Y_R has Laplace transform H_R,
\[
 Eg_s(M_R)=s^{-3}[1-3L_R(s)+3L_R(2s)-L_R(3s)],\qquad
 |Eg_s(M_R)-Eg_s(Y_R)|\le24C_\zeta e_R/s
       \quad(3s\le t_\zeta).
 \tag{VW18}
\]
The constant is exactly the sum 3+3 times 4+9=24 multiplying the VPR5 bound at s,2s,3s. The signs in the finite difference are not replaced by an unjustified Laplace ordering of g_s.

The elementary inequalities 0<=x-(1-exp(-sx))/s<=s x^2/2 and 0<=(1-exp(-sx))/s<=x imply
\[
 0\le x^3-g_s(x)\le\frac32s x^4,\qquad
 E[Y_R^3-g_s(Y_R)]\le36s,\qquad
 E[M_R^3-g_s(M_R)]
   \le C_\zeta r_R+36s+24C_\zeta e_R/s .
 \tag{VW19}
\]
Only the COMPARISON fourth moment is used: EY_R^4<=24 by VW9. The last inequality follows by adding and subtracting EY_R^3 and Eg_s(Y_R), then applying VW17 and VW18. It does not integrate the first bound against M_R, and so introduces no fourth-moment estimate for the actual current mass.

Take s=2/K with K>=K_0=max(1,6/t_zeta). On x>K, g_s(x)<=s^(-3)=K^3/8<=x^3/8. Since x^3-g_s(x) is nonnegative everywhere,
\[
 E[M_R^3\,1_{\{M_R>K\}}]
 \le\frac87 E[M_R^3-g_{2/K}(M_R)]
 \le C_\zeta(r_R+K^{-1}+K e_R).
 \tag{VW20}
\]
This proves VW5. For 0<delta<=1 choose K=K_0 delta^(-1/136); both K^(-1) and K e_R have power 1/136, while delta^(1/72)<=delta^(1/136). For delta=0 keep any K>=K_0 and only then send K to infinity. The finite-difference argument is uniform on the specified SQ tail and does not require a relation between the speed delta_R tends to zero and the radius.

Along a defect-zero branch, first keep K fixed in VW20 and take limsup_n. The result is at most C_zeta/K. Sending K to infinity proves asymptotic cube uniform integrability. To obtain the supremum over all n in VW6, given an error first choose K so the limsup is small, then discard finitely many n, and finally enlarge K to control that finite part; each individual M_(R_n) is bounded. Thus this conclusion is not inferred merely from E M^3<=10 or from matching a finite list of moments without a law limit.

## 6. Self-contained moving W_3 completion

For clarity we state the exact probability principle used here. Let nu_n be any probabilities on [0,1], rho_n=law(Lambda_n E_0), and eta_n probabilities on [0,infinity) with finite third moments. Suppose d_BL(eta_n,rho_n)->0 and
\[
 \int x^3\,\eta_n(dx)-6\int\ell^3\,\nu_n(d\ell)\longrightarrow0 .
 \tag{VW21}
\]
Then W_3(eta_n,rho_n)->0. This principle is not a new probabilistic theorem; a bulk application and quantile proof are already in MS Section 6. We provide the complete argument, including the permitted zero atom.

From any subsequence extract a further one on which nu_n converges weakly to a probability nu on [0,1]. For any bounded continuous phi on [0,infinity), the function ell -> E phi(ell E_0) is bounded continuous by dominated convergence. Hence rho_n converges weakly to rho=law(Lambda E_0), and its third moment converges to 6int ell^3 nu(dell). The bounded-Lipschitz comparison then makes eta_n converge weakly to the same rho. VW21 gives convergence of its third moments to E_rho x^3 as well. This is the crucial endpoint match; a uniform third-moment bound alone would not give it.

Here is a direct proof of the required weak-plus-moment fact on [0,infinity). Couple a weakly convergent sequence of laws with its limit by their generalized quantiles Q_n(U),Q(U), for one U uniform on (0,1). Weak convergence gives Q_n(U)->Q(U) almost surely: bracketing at continuity points of the distribution, or of its nondecreasing quantile, proves it outside the countable exceptional levels of quantile discontinuity. Values are finite for almost every U. Set a_n=Q_n(U)^3 and a=Q(U)^3. They are nonnegative, converge almost surely, and their integrals converge by the third-moment hypothesis. Dominated convergence for min(a_n,a)<=a yields
\[
 E|a_n-a|=Ea_n+Ea-2E\min(a_n,a)\longrightarrow0,\qquad
 E|Q_n(U)-Q(U)|^3\le E|a_n-a|\longrightarrow0 .
 \tag{VW22}
\]
The pointwise inequality holds for all nonnegative real numbers by factoring their cubic difference. It also holds when either is zero; a zero atom causes no exception. This constructs a coupling whose cubic cost tends to zero, so proves W_3 convergence to the limit for eta_n and, separately, rho_n. The triangle inequality gives W_3(eta_n,rho_n)->0 on the extracted subsequence. If the whole original sequence failed, a subsequence bounded away from zero would contradict that extraction. This proves the principle without a unique spectral limit or a fourth actual moment.

Apply it with VW10's weak consequence and VW17. This proves VW6, including the entire chosen SQ branch rather than a newly selected subsequence. VW20 already provided a quantitative cube-tail budget. Conversely the same quantile argument also proves cube uniform integrability on each convergent subsequence; no extra geometric hypothesis is hidden there. W_p convergence for each 1<=p<=3 follows from the coupling inequality W_p<=W_3, if needed. We state no rate for W_3 and no actual moment or exponential tail estimate above order three.

## 7. Scope, source credit and historical order

This completion has two types of new content. First, the three-slot layer/minimum proof is checked on the full Gaussian plane and supplies the missing J_3 bound there. Second, VPR's moving natural-plane scalar law and TQ/MP's complete third response are combined; the finite-difference estimate makes the cubic tail payment quantitative. For compact profiles the third correction is wholly TQ/MP's prior result. The underlying exact DE identity, NP layer mechanism, QT actual translation estimates, VPR small-time/whole-branch theorem, and MS's probability principle retain their source credit.

The profile comparison is one scalar observable at a time. There is no joint law for several noncommuting profile operators, no current-to-native replacement, and no spin-field convergence theorem here. For the full Gaussian, full support on the plane still does not prove recovery by a hard-plane record. A moving nu_R need not have a unique limit and may put mass at zero. VW6 therefore gives neither a positive original native gain nor a positive Binder amplitude, does not remove the hypothetical delta_R->0 assumption, and does not identify a high-strength mean screen. It leaves the original all-real-mesh non-Gaussian conformal scaling-limit problem open.

VPR's late publication was learned after TQ and MP froze. It is an input to this new manuscript only, not retroactively a premise of either. The new Gaussian third-moment proof likewise does not change the compact-only scope of frozen TQ5/MP19. No author or reviewer from another unit is identified with an agent here merely because their local name is root.

## 8. Exact sources and actual reading boundary

All objects below are in TheorySwampland/ising-model. For j=2,3,4,5, P33j means the full prefix research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.j/. The strings and hashes, not a review's conclusion label, identify the adopted bodies. VPR is published at the pin below; at this freeze TQ and MP are adopted as actual canonical immutable objects with actual complete reviews, and their listed paths are planned destinations rather than a claim of already published paths.

| Input and path after unit prefix | Actual Git blob | UTF-8 B / LF | SHA-256 |
|---|---|---:|---|
| VPR, P333 work/natural-plane-deletion-resolvent-and-actual-output.md | 0c5c441ae96188888a8000d45ad13448e403a041 | 39256 /544 | a1df17f210d4a8b6181ae05dcbb3caa6509816556f8281a788b195d98b743143 |
| VPR review, P333 work/review-natural-plane-deletion-resolvent-and-actual-output.md | 43fff1f4e2efa446d4d230ea21078eccfed3d791 | 43339 /478 | 123cfa1fe51b6fb5b52f65332b1d8de2d7233689c9e7839e21dfea265983bda0 |
| VPR audit, P333 input/natural-plane-resolvent-source-audit.md | 5256bacd73787521cfa3a02b727e280a36cbb59a | 10792 /100 | 6f7440b02fee6796e174a8c0a1a53b64bafa4dc4928b888a55ca54c4a0b317fb |
| MP canonical, P332 work/mass-weighted-natural-plane-covariance-deletion.md | a038e7936760a9e66982ad1f4a4785750bf0bd19 | 25715 /272 | 8611fe3012aa42d4849f910990e101ffb11ce0d791aacf2853b4c4b17d64ffaa |
| MP final review, P332 work/review-mass-weighted-natural-plane-covariance-deletion.md | 4024cd7b1e8dd6088f2886ad0d8a638a3c13a965 | 35301 /200 | d007de23926f6a25149d2adb00dd464c1bf9805d8b67e0021a90668047a4b4fb |
| TQ canonical, P332 work/natural-plane-three-query-response.md | 3f5252ed3ea1a932fcc34d42a4e95a90d6c6077a | 25139 /317 | 6f07ce2d563a6953e5806e2d87fd3a19f11d86c17234946f9ad2e44f351fb6fe |
| TQ final review, P332 work/review-natural-plane-three-query-response.md | 46dd879626605ffad071be3dcede1fd2451fde3d | 39326 /192 | 5fcc8bb46286dc4ca971fb03ffb929ae3e444196914cf17bb5b46dd35633d03d |
| NP, P334 work/natural-plane-deletion-moments-batch17.md | 6707a5c144a9bd738648740b2611dfca0ed74434 | 26485 /366 | b1adab352d2548ce36e33ebed3997693419681b924a4b262ebcf8f2c7c5d2127 |
| NP review, P334 work/review-natural-plane-deletion-moments-batch17.md | 8dfeb76ef7912948312ce62a9652d991c105d5e6 | 30035 /396 | ea0711c975bf4dc3fd639ead5cf709e8890e23f457ca175a3670f32a58af6c91 |
| QT, P334 work/sq-plane-trace-and-profile-height.md | edeec517af62002f83b4e71ca8fd41cb6abe7e49 | 24214 /374 | 79a987113f69385d415e1429f2cf3e8f1be4fb0be5badd9f907be342e1a8e088 |
| QT review, P334 work/review-sq-plane-trace-and-profile-height.md | 32c17b3fdb83243626c72199f1e124f67a4e4678 | 17048 /300 | 72b78ff807691d09dc9bc13ca5411107a6935e164021d05543e5e0475b837170 |
| DE, P335 work/deletion-energy-response.md | 17865c6a8961b1b8f948e45893af0626473bb3e1 | 28592 /371 | 099df2dbaad112645f2d77241e62549d94b2bcb86e8cd36581e4dff6c72c6070 |
| DE review, P335 work/deletion-energy-review.md | c122309bbd558bd0f0f116463b769df2bbc09e92 | 19987 /284 | 80252dd018700ba7337de03ae442516fe8f04165716896d259a6dd4651eea6d3 |
| MS canonical, P332 work/original-component-mass-spectral-mixture.md | a555917e380c13b7fb9cffe40219809ac2b0b44b | 33700 /294 | 5d38c98c73f9e176b70d911074a835f6e19653ff08ecbb3464b6856c0f6d5ffd |

The three VPR paths were freshly fetched at the exact published commit ab21816fcb5a6f2c9b21cb491057806e7345d060, with full strings and all listed hashes independently checked. Main lines 1–544, review 1–478 and audit 1–100 were all read semantically through 2026-10-08 17:41:24 UTC. Their finite signed reoptimization, unnormalized descendant cutoff, source/output normalization, fixed-R likelihood construction, spectral measure and moving-law proofs were reconstructed. This is author-side adoption for VW, not a newly commissioned independent VPR review. No VPR code, archived helper, extra metadata package or external primary paper was newly read or run.

MP's entire actual canonical 1–272 was freshly read through 17:32:29, and its final review 1–200 through 17:41:48. Both exact objects were hash checked; no repository path publication is inferred at this author stage. The new weighted cutoff and the compact restriction of its final moment step were checked directly. TQ was previously read completely as the reviewer's subject, including its full canonical and exact reversible binding; for this new author extension its raw 1–153 was freshly reread. Our TQ review is not a new vote on VW.

QT main 1–374/review 1–300 and NP main 1–366/review 1–396 were completely freshly read in the immediately preceding TQ source preparation, with complete path identities at 9917587321b201b817b3a1730c841a8afab7d2fd for QT and 94740374c4b4ee059eca63870c9984e9148b2c2d for NP. Those full readings are retained, not counted twice. For the new Gaussian extension, NP177–249 and QT41–176 plus 214–225 were freshly reread through 17:44:07, specifically checking the full Schwartz increment and sixth norm, the full Gaussian coefficient bound, exact zero-width layer and countable-source scope. DE main 1–371/review 1–284 were fully reread during TQ at 16:45:43, with later exact path binding at f1e5f762256155c41edaa6dff88a4eecd542d95f; here those complete readings are retained. The earlier exact DE pin f93465ecf39d2ed5e3d463e269f907ab161a1e03 has the same bodies.

MS's complete main and its review were previously read and independently reviewed by frontier_intake. Here main 151–254 was freshly reread through 17:42:48 to preserve credit for the old weak-law/matching-third/quantile mechanism. Its bulk inverse spectral moment is explicitly not adopted for this plane. The calibration and actual-current ancestry below these stated inputs—primary SQ/MMS/gradient results, PC/MD, finite switching, ID/DS, CLK and the full critical construction—is not claimed to be a fresh complete primary audit in this task. VPR's review has its own broader reading ledger; that is not copied as ours.

The earlier SR main 4ea05ef25c6de8851f465e191bbe4da0d314fa91, 420 LF, and review 110e760180c68a8ea3babbb2f7f0b031873f6563, 197 LF, at peer334's supplied pin 3e1b7d7171ec1a0bc6fc0ce1dcc506c7ab73aad0 were fully read for an earlier direction by 17:33:17. Their shared-root size-bias law and Gaussian cosh identity are credited existing results but are not premises of VW. We do not assume that two individually rooted positive components cover a full union component. No search for a higher mass moment, numerical fixture, simulation, new current enumeration or new external-paper search supports this proof.

The planned main path is work/natural-plane-cubic-wasserstein-completion.md and its review path is work/review-natural-plane-cubic-wasserstein-completion.md in P332. At this author freeze the full manuscript is an in-memory text only; no immutable object, path, tree, commit, ref or Forum post is claimed to have been written. A later exact single-object preservation, independent review, canonical binding or publication must record its own actual event without altering this freeze history. This final paragraph records the original author freeze and its proof-specific source scope. The exact raw was subsequently saved as 805c3c789e68d7dae8ea65f20ef70ee0ffee176e and fully read back at 2026-10-08 17:52:23 UTC. Its separately actual complete raw-review prefix is 3e22e4826d6d9fa0081fd3232937f6290607ef30, 35926 B /246 LF, SHA-256 1b594be2cee856ab3983c3caf653f9c6bff0af0e0a948c61e9faec294f4ad89f, read back at 2026-10-08 18:08:03 UTC. Canonical binding and repository path/tree/commit/ref publication are distinct later operations. No later theorem is inserted as a premise of the frozen proof.
