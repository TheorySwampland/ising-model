# A plane-heavy positive source and a fourth-Hermite obstruction

Research date: 2026-10-08 UTC. Unit Ising 3.3.2. Joint author work by this unit's coordinating investigator root and branch_energy_audit. Root proposed adding a naturally weighted microscopic plane to the Gaussian positive source and transferring its Binder smallness through the existing SQ trace theorem. The writer reconstructed that transfer, the exact normalizers and channel embedding, and derived the repeated-diagonal fourth-Hermite lower bound below. Both are authors; this candidate requires a new complete nonauthor review. The canonical links the [complete nonauthor review](review-plane-heavy-source-and-hermite-obstruction.md), which found no required mathematical, normalization or scope correction. Author-freeze statements in this paragraph are historical; the review and subsequent immutable-object preservation are separate later acts.

The inputs keep their original authorship. In particular QT belongs to Ising 3.3.4, as verified in the actual repository tree; the initially supplied 3.3.3 path was incorrect and returned 404. QT already proves the same-SQ plane/slab approximation, all fixed joint trace moments and the natural plane normalization. None of those old results is claimed anew. The newly published peer334 NP also already supplies a quantitative mixed bulk-plane deficit transfer and small original-current plane covariance-deletion moments. Its discrete-layer method is credited in the strengthened auxiliary-source estimate below. The present note proves an auxiliary-source consequence and a necessary condition for covariance-matched Gaussian approximation of the actual naturally weighted plane output. It neither proves nor refutes a Gaussianizing branch of the original bulk field.

## 1. The original state and the plane-heavy auxiliary coefficients

Use the prescribed critical nearest-neighbor zero-field free state on Z^3 and the SAME SQ list used in QT, DO and the original Gaussian source. Write i=(h,z), h in Z and z in Z^2; choosing another coordinate normal is equivalent by lattice symmetry. At each fixed original SQ radius R, let
\[
 w_R(i)=e^{-|i|_2^2/(2R^2)},\quad W_R=\sum_iw_R(i),\quad
 X_R=\sum_iw_R(i)\sigma_i,\quad V_R=EX_R^2,\quad
 \lambda_R=(G*w_R)(0),\quad
 D_R=-\kappa_4(X_R),\quad \delta_R=D_R/(2V_R^2).
 \tag{PH1}
\]
All these remain the original full Gaussian quantities. The accepted original estimates are W_R asymp R^3, V_R asymp W_R lambda_R, G*w_R<=lambda_R and cR^(3/2)<=lambda_R<=CR^2 on SQ. At each fixed R the coefficient sums are finite. Infinite-source moments are obtained by absolute coefficient truncation after the prescribed free-state construction.

Fix a nonzero, nonnegative zeta in C_c^infinity(R^2). Define a new deterministic positive coefficient array and its spin sum:
\[
 h_R(h,z)=R\zeta(z/R)1_{\{h=0\}},\qquad
 f_R'=w_R+h_R,\qquad X_R'=\sum_i f_R'(i)\sigma_i,\qquad
 W_R'=\sum_i f_R'(i),\quad V_R'=E(X_R')^2 .
 \tag{PH2}
\]
The prime is an auxiliary source, not a change of the Ising state. We do not replace any original pair-current law by the endpoint law associated with f_R'. Where a later current application uses the original Gaussian-source record, it must keep that original record.

To avoid assuming that the maximum potential of an asymmetric plane test is at zero, define explicitly
\[
 \Lambda_R'=\sup_{x\in\mathbb Z^3}(G*f_R')(x),\qquad
 q_R'(i)=f_R'(i)/\Lambda_R',\qquad
 K_R'=\sqrt{q_R'}\,G\sqrt{q_R'} .
 \tag{PH3}
\]
The supremum, rather than a selected potential value, is the normalization used below. It is finite and comparable to lambda_R; its proof is included next.

## 2. What the existing QT estimates really give

The newly read QT1–QT13, QT21, QT24 and QT30 give on this very list:
\[
 \begin{split}
 G(x)&\le C
 \begin{cases}
 \lambda_R R^{-3/2}(1+|x|_\infty)^{-3/2},&|x|_\infty\le R,\\
 \lambda_R R^{-2}(1+|x|_\infty)^{-1},&|x|_\infty\ge R,
 \end{cases}\\
 T_R^m(\zeta)&=\frac R{\sqrt{V_R}}\sum_z\zeta(z/R)\sigma_{(m,z)},
 \qquad \sup_m\|T_R^m(\zeta)\|_2\le C_\zeta .
 \end{split}
 \tag{PH4}
\]
Both branches of the spatial bound are retained. This is not an assumed all-scale pure-power law. Fix a nonnegative smooth rho supported in (-1,1) with integral one. For 0<epsilon<=1 put rho_epsilon(s)=epsilon^(-1)rho(s/epsilon) and
\[
 L_{R,\epsilon}=\frac1R\sum_m\rho_\epsilon(m/R),\qquad
 Y_{R,\epsilon}=\frac1{\sqrt{V_R}}
    \sum_{(m,z)}\rho_\epsilon(m/R)\zeta(z/R)\sigma_{(m,z)} .
 \tag{PH5}
\]
At each fixed epsilon, L_{R,epsilon}->1 as R->infinity. When R epsilon>=1 it is uniformly bounded. QT21 proves, including the discrete mass error,
\[
 \|T_R^0(\zeta)-Y_{R,\epsilon}\|_2
 \le C_\zeta\bigl[|1-L_{R,\epsilon}|
                   +L_{R,\epsilon}\epsilon^{1/4}\bigr].
 \tag{PH6}
\]
This is precisely the already proved microscopic-plane/thin-layer comparison. The limit order is first R on the original SQ with epsilon fixed, and only then epsilon down to zero. No bound at an arbitrary simultaneously shrinking epsilon_R is asserted.

Here is the uniform potential comparison needed for the auxiliary rates. The support of zeta lies in a fixed square. For any fixed x, the number of its planar support points within distance r is at most C min((r+1)^2,R^2). A decreasing radial majorant with PH4, summed using these two-dimensional ball counts, gives
\[
 \sup_x\sum_z\zeta(z/R)G(x-(0,z))
 \le C_\zeta\lambda_R/R .
 \tag{PH7}
\]
For an explicit split, first discard the normal separation in the decreasing radial majorant and use the tangential distance r=|z-x_parallel|_infinity. Its two-dimensional near shells r<=R have contribution at most C lambda_R R^(-3/2) sum_{r<=R}(r+1)^(-1/2)<=C lambda_R/R. For larger tangential r, dyadic annuli and the bound C R^2 on the number of support points give C lambda_R R^(-2) times sum_{j>=0}R^2/(2^j R)<=C lambda_R/R. The argument is uniform even when x is far from the plane or its support; it does not assume a relative Harnack inequality or a maximizer at the origin. The atom r=0 is included.

Since (G*w_R)(0)=lambda_R, PH7 gives lambda_R<=Lambda_R'<=C_zeta lambda_R. Lattice Riemann sums give W_R'=W_R+R sum_z zeta(z/R) asymp W_R. Moreover
X_R'/sqrt(V_R)=X_R/sqrt(V_R)+T_R^0(zeta). Its L2 norm is bounded by 1+C_zeta, while entrywise G>=0 and f_R'>=w_R give V_R'>=V_R. Consequently
\[
 \lambda_R\le\Lambda_R'\le C_\zeta\lambda_R,\qquad
 W_R'\asymp_\zeta W_R,\qquad
 V_R\le V_R'\le C_\zeta V_R,\qquad
 V_R'\asymp_\zeta W_R'\Lambda_R',\qquad
 0\preceq K_R'\preceq I .
 \tag{PH8}
\]
For the last assertion use the Schur vector sqrt(f_R'), which is strictly positive because w_R>0. For finite vectors take absolute values first and use
sum_j G(i,j)f_R'(j)<=Lambda_R'. Positive definiteness comes from the covariance form. Finite restrictions pass to a bounded positive operator, with trace sum_i q_R'(i)=W_R'/Lambda_R'<infinity at each fixed R. No covariance Loewner comparison under deletion is needed. For every genuine free domain H, its zero-extended covariance G_H is entrywise between zero and G, so the same argument gives ||sqrt(q')G_Hsqrt(q')||<=1.

## 3. Binder smallness transfers, with the two limits kept separate

Define D_R'=-kappa_4(X_R') and delta_R'=D_R'/(2(V_R')^2). The finite Lebowitz fourth inequality, including all repeated physical labels, gives nonnegative entries -kappa_4(sigma_i,sigma_j,sigma_k,sigma_l). It passes to the prescribed state. Thus D_R'>=0. Only this same-graph coefficient comparison is needed in this section; no new fourth-order coupling monotonicity claim is made.

For fixed epsilon define the positive thickened source
f_{R,epsilon}(m,z)=w_R(m,z)+rho_epsilon(m/R)zeta(z/R), with spin sum X_{R,epsilon}. On the compact support of the extra term, w_R has a lower bound depending only on the support of zeta, because epsilon<=1. Therefore, pointwise,
0<=f_{R,epsilon}<=C_zeta,rho epsilon^(-1) w_R. Multilinearity and entrywise nonnegative fourth deficit imply
\[
 0\le D_{R,\epsilon}:=-\kappa_4(X_{R,\epsilon})
 \le C_{\zeta,\rho}\epsilon^{-4}D_R .
 \tag{PH9}
\]
The comparison is valid for the entire summable sources by first truncating all four coefficient slots and then passing absolutely convergent sums. It never divides by a possibly small variance on a deleted domain.

Set U_R=X_R'/sqrt(V_R) and U_{R,epsilon}=X_{R,epsilon}/sqrt(V_R). PH4 and the positive layer average in PH5 give uniform L2 bounds for both, whenever R epsilon>=1. Because each of their source arrays is nonnegative, the ordinary ferromagnetic Wick moment bound gives
E|U_R|^6 and E|U_{R,epsilon}|^6 bounded by a constant independent of epsilon and R in that range. This conclusion is applied separately to the two positive arrays. It is not the false claim that one signed spin sum is pointwise dominated by the absolute value of another spin sum.

For any two such centered variables U,V, Cauchy–Schwarz and
|U^4-V^4|<=4|U-V|(|U|+|V|)^3 give
|EU^4-EV^4|<=C||U-V||_2. Likewise their bounded second moments give
|3(EU^2)^2-3(EV^2)^2|<=C||U-V||_2. PH6 thus yields the quantitative bound
\[
 0\le\delta_R'
 \le C_{\zeta,\rho}\left[
       \epsilon^{-4}\delta_R
       +|1-L_{R,\epsilon}|
       +L_{R,\epsilon}\epsilon^{1/4}\right],
 \qquad R\epsilon\ge1 .
 \tag{PH10}
\]
We used V_R'>=V_R to replace its denominator by the original V_R^2 in this upper bound. Constants do not depend on epsilon or R.

The mollifier proof already implies delta_R'->0 on every specified original same-SQ branch with delta_R->0: first fix epsilon, take the scale limsup in PH10, and only then let epsilon decrease to zero. Its discrete mass error has not been suppressed.

Before this manuscript was frozen, a newly published peer334 NP main and review were read in full. NP18–NP23 use an EXACT discrete layer to obtain a quantitative mixed bulk-plane fourth-defect bound. Applying that credited method to all four auxiliary-source slots strengthens the preceding consequence to
\[
 \boxed{\qquad
 0\le\delta_R'\le C_\zeta\delta_R^{1/17},
 \qquad R\hbox{ on the original SQ tail}.
 \qquad}
 \tag{PH11}
\]
Here is the complete additional argument. For an integer 0<=h<=R, replace T_R^0 in U_R by
(2h+1)^(-1) sum_{m=-h}^h T_R^m and denote the resulting normalized variable U_{R,h}. Its positive source coefficients are
w_R(m,z)+[R/(2h+1)]1_{|m|<=h}zeta(z/R). They are at most C_zeta R/(h+1) times w_R, because the normal Gaussian factor is bounded below on |m|<=R and zeta has compact support. Their normalized variance and sixth moment are uniformly bounded, by PH4, Minkowski and the positive-source Wick bound. QT6 gives ||U_R-U_{R,h}||_2<=C_zeta(h/R)^(1/4). This error is EXACTLY zero when h=0. The same fourth-moment calculation used above therefore gives
delta_R'<=C_zeta{delta_R[R/(h+1)]^4+(h/R)^(1/4)}.
For 0<delta_R<=1 choose h=floor(R delta_R^(4/17)). Then h+1>=R delta_R^(4/17) and h/R<=delta_R^(4/17); each term is at most C_zeta delta_R^(1/17). In the microscopic h=0 branch the error vanishes and delta_R R^4<=delta_R^(1/17) follows from the same inequalities. If delta_R=0, use h=0 directly in the coefficient comparison. This proves PH11 for every eligible R without another subsequence or a rate assumption.

The power 1/17 is a sufficient estimate, not claimed optimal. NP's prior bound has two fixed original-bulk slots and power 1/9; PH11 applies its method with four auxiliary slots. This is an explicit credited extension, not an independent discovery of the discrete-layer mechanism. No Gaussian continuum covariance is assumed. Ordinary finite-source/free-box limits, when required, precede every scale limit.

## 4. The natural plane is a bounded multiplier of these auxiliary rates

For the same nonzero zeta let lambda_R^pl be QT29's covariance norm of
sqrt(zeta(z/R)) G((0,z-w)) sqrt(zeta(w/R)). QT30 proves
lambda_R^pl asymp_zeta lambda_R/R on the original SQ. Its proof already includes the diagonal, the positive patch lower bound and all fixed support diameters.

The original bulk target remains X_R, not X_R'. In the q_R' coordinates its normalized coefficient norm is bounded:
\[
 \sum_i \frac{(w_R(i)/\sqrt{V_R})^2}{q_R'(i)}
 =\frac{\Lambda_R'}{V_R}\sum_i\frac{w_R(i)^2}{f_R'(i)}
 \le\frac{\Lambda_R'W_R}{V_R}\le C_\zeta .
 \tag{PH12}
\]
The naturally calibrated plane precision s_{(0,z)}=alpha zeta(z/R)/lambda_R^pl, zero off the plane, has the exact expression s_i=q_R'(i)d_i with
\[
 d_{(0,z)}
 =\frac{\alpha\Lambda_R'\zeta(z/R)}
        {\lambda_R^{\rm pl}[w_R(0,z)+R\zeta(z/R)]},
 \qquad d_i=0\ \hbox{off the plane},\qquad
 0\le d_i\le\frac{\alpha\Lambda_R'}{R\lambda_R^{\rm pl}}
 \le C_\zeta\alpha .
 \tag{PH13}
\]
At zeta=0 this is zero with a positive denominator. Thus the operator and target-weight conditions for a small-strength experiment can be made uniform in this auxiliary coordinate system. The source coefficients and observer rates have distinct roles: introducing q' does not alter the original spin prior or license replacing an original current mixture by the f'-endpoint mixture.

PH8, PH11 and PH12 are not the full hypotheses of DO. In particular DO5–DO7 and its complete Hermite-tail argument use the geometry of the Gaussian bulk weights, as explained below. A bounded multiplier of q' is not a bounded multiplier of the original q=w/lambda; the latter height on the natural plane remains of order R by QT33. No prior bounded-profile theorem is silently extended.

## 5. An exact finite fourth-Hermite lower bound

The following lemma does not use a critical assumption. Let sigma=(sigma_i)_{i in I} have any zero-field finite spin marginal, with sigma_i in {-1,+1}, E sigma_i=0 and covariance G_I. Let q_i>=0, alpha>=0, U_i=sqrt(alpha q_i)sigma_i, Y=U+N with independent standard Gaussian N, and
A=alpha sqrt(q)G_I sqrt(q). Assume ||A||<=alpha. Let P be the ACTUAL law of Y and Q=N(0,I+A) its covariance-matched Gaussian.

For every finite I,
\[
 \boxed{\quad
 \chi^2(P\Vert Q)
 \ge\frac{\alpha^4}{6(1+\alpha)^4}\sum_{i\in I}q_i^4 .
 \quad}
 \tag{PH14}
\]
This is the forward divergence of the actual output from its matched Gaussian. It is not either direction of the actual original/deleted output likelihood ratio.

Here is the full normalization. Put T=(I+A)^(-1/2) and Z=TY. Then Z has mean zero and covariance I, and its density nu against standard Gaussian has a finite L2 norm. Finiteness follows directly because P is a finite mixture of translates of unit-covariance Gaussians and Q has covariance at least I; each squared mixture term divided by Q has an integrable Gaussian quadratic form. This is a finite-dimensional existence statement, not a scale-uniform estimate.

Let H_4 be the symmetric multivariate probabilists' Hermite tensor and D_4=E_P H_4(Z). Gaussian orthogonality with the convention
nu=1+sum_{n>=1}D_n:H_n/n! gives
\[
 \chi^2(P\Vert Q)\ge\frac{\|D_4\|_{\rm HS}^2}{4!},
 \qquad
 D_4=\kappa_4(Z^{\otimes4})
      =T^{\otimes4}\kappa_4(U^{\otimes4}) .
 \tag{PH15}
\]
The equality with the fourth cumulant uses the exactly matched covariance, not an approximation. Independent Gaussian noise has no fourth cumulant. The tensor sums are over ordered indices and include every repetition.

Every eigenvalue of T is at least (1+alpha)^(-1/2), so on the fourth tensor power
||T^{tensor4}C||_HS^2>=(1+alpha)^(-4)||C||_HS^2. The fully repeated physical terms satisfy exactly
\[
 \kappa_4(U_i,U_i,U_i,U_i)=-2\alpha^2q_i^2,\qquad
 \|\kappa_4(U^{\otimes4})\|_{\rm HS}^2
 \ge4\alpha^4\sum_iq_i^4 .
 \tag{PH16}
\]
Combining PH15–16 gives 4/4!=1/6, proving PH14. At alpha=0 both sides are zero; zero q coordinates may be kept as pure-noise coordinates. No commuting assumption on T and the cumulant tensor is made.

The same lemma holds for a genuine free domain H with zero signal outside H: replace the sum in PH14 by sum_{i in I cap H}q_i^4, and use its zero-extended covariance. Coordinates outside H have zero fourth cumulant. Therefore a putative bound uniform over all genuine free domains must in particular accommodate PH14 on the original unpunctured state. We do not need to construct a special hole or assume a current component can realize an arbitrary deletion.

## 6. Actual finite marginals and the necessary plane condition

At fixed R the full q_R' is summable. The actual countable output of the original state and its covariance-matched centered Gaussian are consistent probability laws on the coordinate product space. This follows from their finite-dimensional marginals and does not assume an ell2-valued noise sample. Define chi-square for arbitrary two probabilities as the extended divergence, with value infinity if the required absolute continuity or square integrability fails. Data processing gives
chi^2(P_full||Q_full)>=chi^2(P_I||Q_I) for every finite I.

Each principal covariance obeys the finite norm bound in PH8. Apply PH14 to every finite I and increase I:
\[
 \chi^2(P_{R,\alpha}'\Vert Q_{R,\alpha}')
 \ge\frac{\alpha^4}{6(1+\alpha)^4}
       \sum_{i\in\mathbb Z^3}(q_R'(i))^4 .
 \tag{PH17}
\]
No preexisting full density, infinite tensor norm or uniform higher likelihood moment is used to pass this lower bound. Infinite values on either side are allowed by the general statement; at each fixed R the displayed rate sum is finite here. Finite outer boxes can be removed first on any fixed observer by convergence of finite spin marginals; equivalently the proof already applies to that exact infinite-state marginal.

Because zeta is nonzero and nonnegative smooth, it is bounded below on some positive square patch. Elementary Riemann sums give sum_z zeta(z/R)^4 asymp_zeta R^2 on a scale tail. PH8 then implies
\[
 \sum_i(q_R'(i))^4
 \ge\frac{R^4}{(\Lambda_R')^4}\sum_z\zeta(z/R)^4
 \ge c_\zeta\,\frac{R^6}{\lambda_R^4}.
 \tag{PH18}
\]
There is a still more direct version for the naturally calibrated PLANE ONLY channel. Put q_R^pl(0,z)=zeta(z/R)/lambda_R^pl and zero elsewhere. Its support is finite at each R, and its weighted covariance operator has norm exactly one by the definition of lambda_R^pl. Consequently PH14 and QT30 give, for its actual spin output and matched Gaussian,
\[
 \chi^2(P_{R,\alpha}^{\rm pl}\Vert Q_{R,\alpha}^{\rm pl})
 \ge\frac{\alpha^4}{6(1+\alpha)^4}
       \frac{\sum_z\zeta(z/R)^4}{(\lambda_R^{\rm pl})^4}
 \ge c_\zeta\frac{\alpha^4}{(1+\alpha)^4}
          \frac{R^6}{\lambda_R^4}.
 \tag{PH19}
\]
This second inequality needs no auxiliary current or full countable-output construction. All microscopic repeated indices occur in the genuine finite plane experiment.

For either the full auxiliary-rate output in PH17 or the natural plane output in PH19, convergence of its displayed matched chi-square to zero at ANY ONE fixed alpha>0 requires
\[
 \boxed{\qquad
 \lambda_R/R^{3/2}\longrightarrow\infty
 \quad\hbox{along the same scale sequence}.
 \qquad}
 \tag{PH20}
\]
The proof simply rewrites R^6/lambda_R^4=(R^(3/2)/lambda_R)^4. In particular a subsequence with lambda_R<=B R^(3/2) has a strictly positive lower bound in PH19 for that fixed alpha. The assertion is unconditional as a necessary channel condition; Binder smallness was not used in PH14–20.

Nothing here decides whether an actual original same-SQ Binder-vanishing branch must already satisfy PH20. It would be invalid to combine an unproved upper bound on that ratio with PH11 and announce a contradiction. It would also be invalid to call PH20 a positive non-Gaussian amplitude of the bulk spin field. It is a microscopic-coordinate obstruction to a particular growing-dimensional matched-output approximation. For schedules alpha_R->0 the explicit lower bound still holds, but unnormalized convergence at vanishing strength does not by itself imply PH20.

## 7. Which DO inputs transfer and which still need proof

DO's finite fourth free-domain comparison transfers to a positive f_R' with the same full-state normalization, and its common-positive-source absolute higher-cumulant inequality likewise has no Gaussian-source restriction at that algebraic stage. PH11 therefore supplies small absolute cumulant mass in that sense. This does not give a Hilbert–Schmidt tensor bound or a complete output-density bound: an L1 estimate over the source slots is a different quantity.

DO5 uses the Gaussian probability weights w/W with three-dimensional uniform ball masses. The plane-heavy probability f_R'/W_R' instead has a nonzero two-dimensional component. On its positive patch the mass of a small radius-r ball is of order (r/R)^2, including a point mass of order R^(-2). Replacing the old three-dimensional volume factors by the old proof verbatim is unjustified. PH16 records one exact repeated-coordinate contribution that such a replacement must retain.

DO7 separately needs an original uniform triangle trace, beyond an operator norm bound. Its complete Fisher and positive/inverse matched-moment anchors depend on that trace, and those anchors in turn control the entire Hermite tail in DO13. For the auxiliary rate, nonnegative triangle entries give the elementary necessary bound
\[
 \operatorname{Tr}\bigl[(K_R')^3\bigr]
 =\sum_{i,j,k}q_i'q_j'q_k'G_{ij}G_{jk}G_{ki}
 \ge\sum_i(q_i')^3
 \ge c_\zeta\,\frac{R^5}{\lambda_R^3}.
 \tag{PH21}
\]
All equal indices use G_ii=1. Thus retaining DO7's O(1) triangle anchor would at least require lambda_R>=c R^(5/3). This is stronger than the necessary fourth-Hermite condition PH20 and is only a diagnostic of that particular proof route. A divergent crude Fisher upper bound does not prove divergence of the actual Fisher information.

For comparison only, if one additionally assumed a two-sided pure-power envelope G(x) asymp (1+|x|)^(-p), with 1<p<=3/2, then lambda_R asymp R^(3-p). PH21 would already diverge for p>4/3, whereas PH18 has no repeated-fourth-diagonal obstruction when p<3/2. The familiar plane triangle cluster count also has strict continuum margin 4-3p, so a direct triangle-summability proof asks for p<4/3. This paragraph is conditional diagnostic information, not a new power law or a claimed matched-output impossibility throughout p in (4/3,3/2).

A natural possible route would require a finer complete matched-density/Fisher-tail mechanism capable of using the fourth-order cancellation instead of the old crude triangle anchor. That mechanism has not been proved here. The newly read peer334 NP ALREADY supplies the correctly normalized original-Q mean E Gamma_plane<=C_zeta delta_R^(1/36), each fixed power below 3/2 tending to zero, and both covariance-matched Gaussian-reference KL directions bounded by C_zeta alpha^2 delta_R^(1/36). Those are established credited improvements, not unpaid mean estimates or new claims here. NP obtains a polynomial first-moment tail O((1+x)^(-1/2)) from the plane weak-L^(4/3) kernel. It explicitly supplies no exponential covariance moment; its abstract endpoint example is not an Ising counterexample. Thus the bulk GE/GX exponential gluing cannot simply be carried over.

PH19 compares the actual ORIGINAL plane output to ITS OWN matched Gaussian. NP's Gaussian-reference bound compares the ORIGINAL matched Gaussian with a genuinely DELETED matched Gaussian under the original independent current record. These are different pairs of laws. The positive lower bound in PH19, when its additional ratio premise holds, is entirely compatible with a small NP reference-to-reference distance. Neither theorem alone identifies the true actual-output likelihood denominator or pays a natural-plane Xi comparison. No exponential covariance-tail or actual deletion Xi estimate is obtained by PH11 or PH20.

## 8. Sources, exact identities and actual reading scope

The four main/review objects below were freshly read in FULL during this continuation and independently matched, as complete strings, to their actual paths at pin 9917587321b201b817b3a1730c841a8afab7d2fd. A recursive tree fetch returned all 4707 entries with truncated=false. It located QT in unit 3.3.4 and DO in unit 3.3.3. Initial fetches of the incorrectly supplied 3.3.3 QT paths returned 404; no read or path binding to those nonexistent locations is claimed.

Prefixes P4=research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/ and P3=research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/.

| Actual source/path | Git blob | UTF-8 B / LF | SHA-256 | Fresh reading |
| --- | --- | ---: | --- | --- |
| QT, P4 work/sq-plane-trace-and-profile-height.md | edeec517af62002f83b4e71ca8fd41cb6abe7e49 | 24214 /374 | 79a987113f69385d415e1429f2cf3e8f1be4fb0be5badd9f907be342e1a8e088 | complete LF1–374 |
| QT review, P4 work/review-sq-plane-trace-and-profile-height.md | 32c17b3fdb83243626c72199f1e124f67a4e4678 | 17048 /300 | 72b78ff807691d09dc9bc13ca5411107a6935e164021d05543e5e0475b837170 | complete LF1–300 |
| DO, P3 work/uniform-genuine-deletion-output-relative-entropy.md | e34cc6701e6e18b55219bf075871a0b50cd7ff16 | 39292 /491 | 069a4e032f053ccc645590d9f691976014771a0c45785c6b5d9cc0674f69967b | complete LF1–491 |
| DO review, P3 work/review-uniform-genuine-deletion-output-relative-entropy.md | 3d46bcf427e6bd168b8c1707a2580d40ac551551 | 29973 /277 | af1898241614a6e0cd2110c3fad5a84147c8d8877911d2b84def4958d12b3f76 | complete LF1–277 |

The previously adopted proof ranges and primary boundaries of QT's SQ, spatial-gradient, Wick, plane-trace and plane-normalization inputs remain those declared in QT and its full review. This note freshly reconstructs the cited formulas' uses, not every upstream proof or the original primary papers. In particular QT6–8 and QT30–33 are old inputs, not new claims by this unit.

For the diagnostic discussion of DO5, FO was freshly path-fetched at pin 902d8891c7e8411fe958134120487b5b4893949b, P3 work/fixed-odd-degree-binder-budget.md, actual86757448b5cd6219ddf1c062a62f7247c12813b3, 27308 B /370 LF, SHA25662e15d5c89d40906138edc6dde384d68bd8e0428c2895c3309a79917cafde9e7. The fresh proof reading is LF44–245: finite pair avoidance, fractional matching diagrams, the three-dimensional discrete cluster estimate, and positive-source absolute cumulant mass. Its other sections and entire independent review were not freshly read in this task and are not claimed so. They retain the older reading records used in the already published DO/GX line. No FO conclusion for the new plane-heavy geometry is assumed.

The late bounded intake used exact newer pin 94740374c4b4ee059eca63870c9984e9148b2c2d. It occurred after the first PH draft but before this final author freeze. The following three actual path bodies were fetched, independently hashed and read in full, with a truncated combined display explicitly repaired by rereading NP review LF245–301:

| Late source/path | Actual Git blob | UTF-8 B / LF | SHA-256 | Fresh reading |
| --- | --- | ---: | --- | --- |
| NP, P4 work/natural-plane-deletion-moments-batch17.md | 6707a5c144a9bd738648740b2611dfca0ed74434 | 26485 /366 | b1adab352d2548ce36e33ebed3997693419681b924a4b262ebcf8f2c7c5d2127 | complete LF1–366 |
| NP review, P4 work/review-natural-plane-deletion-moments-batch17.md | 8dfeb76ef7912948312ce62a9652d991c105d5e6 | 30035 /396 | ea0711c975bf4dc3fd639ead5cf709e8890e23f457ca175a3670f32a58af6c91 | complete LF1–396 |
| NP author intake, P4 input/batch-17-plane-source-intake.md | 014ab6c9f70e61683b665b03c2cbea1f867063eb | 9770 /42 | 3344b7ae4bc0143c4b02aef45b30d3eee8439953f3e4b67665fafcb9c10a7725 | complete LF1–42 |

The adopted late mathematical input is NP's exact discrete-layer method and its documented original-current plane mean/moment result, with the normalizer and cutoff steps reconstructed from the actual text. Its review is a source audit, not an additional independent review of PH. Reading the NP author intake does not inherit that author's fourteen-source full-reading claims. The newly named conditional-half-space-field-gaussian-shape-batch17.md and its review were NOT read or adopted here. NP does not state the present four-slot auxiliary Binder estimate or the repeated-diagonal Hermite necessary condition; this is a comparison limited to the fully read files, not a repository-wide or literature-wide priority claim.

The writer's previous GX authorship and related source audits are disclosed input roles, not independent votes on this new PH result. Root's heavy-source/Binder-transfer proposal is substantive author input; the repeated-diagonal Hermite obstruction was developed by the writer. Names root in peer papers refer to their own investigators, not automatically this unit's coauthor.

All claims here are analytic. There was no new numerical test, lattice simulation, graph search, infinite-current truncation or external-primary search. OP and every previous frozen main/review remain unchanged. At this freeze the new author text is only in memory; no immutable save, path/tree/commit/ref publication or independent acceptance is pre-certified. The original fixed-lattice non-Gaussian conformal-limit problem remains OPEN. This final paragraph records the original author freeze and its proof-specific source scope. The exact raw was subsequently saved as 06709600711eb4b2f59a292e254512f46e5b2590 and fully read back at 2026-10-08 16:25:50 UTC. Its separately actual complete raw-review prefix is 775d721d910c8f7193f6537e5209df3ac007e8c8, 39036 B /239 LF, SHA-256 bb4151f14269e0680d860ee460b6d00faa3215207b8747ffe80cf7622a80889c, read back at 2026-10-08 16:49:12 UTC. Canonical binding and repository path/tree/commit/ref publication are distinct later operations. No later theorem is inserted as a premise of the frozen proof.
