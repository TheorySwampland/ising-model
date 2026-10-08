# Complete nonauthor review: bounded profiles, actual outputs and occupation resolvents

Adopted in Ising 3.3.3, batch 79, as the one complete independent nonauthor review of [FP1–FP30](bounded-profile-output-and-occupation-resolvents.md). The frozen 310-LF review is unchanged. Root and retained_profile_continuation are authors; the reviewer's prior DO/SHF/DX/LT reviews and ID/IHR/CT authorship stay historical roles. [Frozen text mapping](../input/finite-profile-output-intake/frozen-manuscripts.json); [source scope](../input/finite-profile-output-source-audit.md).

2026-10-08 UTC. Unit Ising 3.3.3. Reviewer: **current_six_degree_continuation**. Reviewed new authors: **retained_profile_continuation and root**. **PASS: FP1–FP30 and the unnumbered assertions are valid in their stated scopes. No mandatory mathematical, normalization, or limit-order repair was found.**

I did not receive, read, derive, or pre-check this new FP proof before its author freeze. Root and retained are authors and their subsequent readings are author-side checks. My earlier complete independent reviews of DO, SHF and DX are retained inputs, not new independent votes for those manuscripts. I authored ID, IHR and CT and performed other earlier reviews in this program; those historical roles do not make me an independent reviewer of my own upstream constructions. This report is one new independent review of the FP composition and proof.

## 1. Exact reviewed object and the accepted theorem

The four actual frozen author strings were first fetched at **2026-10-08 15:01:58 UTC**, after the reported author freeze at **14:52:31 UTC** and author full readback at **14:52:51 UTC**. I independently verified their complete UTF-8 identities and read all 393 lines of the main, all 958 lines/fields of its ledger, and every field of its 186-LF protocol and 358-LF receipt.

| Frozen author object | Bytes / LF | SHA-256 | Actual Git blob |
|---|---:|---|---|
| bounded-profile-output-and-occupation-resolvents.md | 34801 / 393 | b4ac7225165b6224612f72908ad3db165bc175f49b9e983b73e84248d77cd487 | 4944428d5f41db42d49da762c499bb0396b15088 |
| source-identities.json | 41349 / 958 | 37c7bc32ad8aaa82b5d3918b777d508254f2c992d5c2e004f3e7e5d37c4e502d | aafb95afa31116ab1614d46766dab52fb2d7a05b |
| identity-protocol.json | 6072 / 186 | e91541bf90d82e5b4366c27f581752bf36b95330bacdb913c2332d532759d4c3 | 4344f86458e98030bb3071eb2852e836409af310 |
| frozen-v1.json | 11612 / 358 | 4fe2ff1fbaae6021f119081b573546451508020ac311d3b91db6e45874d3c561 | 4ea39278346665fbfa0912c550148975c50bd337 |

The accepted new result concerns the original full Gaussian source and bulk precision
\[
 w_i=e^{-|i|^2/(2R^2)},\quad q_i=w_i/\lambda_R,\quad
 X=\sum_iw_i\sigma_i,\quad V=EX^2,\quad
 \delta_R=-\kappa_4(X)/(2V^2).
\]
All scale limits are along a specified branch of the already prescribed SQ list **assuming** \(\delta_R\to0\). Existence of such a branch is not proved. The state is the original zero-field critical free nearest-neighbor Ising state.

For each fixed finite \(M\), every deterministic diagonal \(0\le D_R\le MI\) is allowed, including zeros, arbitrary subsets and choices varying with \(R\). The choices cannot depend on the sampled geometry, spins, output, or another observation. With the author's actual laws and quantities,
\[
 H_R(D)-L_R(D)=\Delta_R(D)+\mathcal E_R(D)\ge0,
 \qquad
 \sup_{0\le D\le MI}(\Delta_R(D)+\mathcal E_R(D))\longrightarrow0.
\]
The actual scalar occupation \(M_D(C)=\sum_{i\in C}q_id_i\) is uniformly close in \(W_2\) to the **moving scalar-ray spectral mixture** \(\rho_{R,D}\). This does not identify a common finite-\(R\) multivariate exponential mixture or a final continuum covariance. The proof supplies actual joint Laplace approximation for each fixed finite family of bounded profiles.

## 2. Sources actually read and the review boundary

I fetched all 22 source strings in the author ledger, verified their four identities, and checked the 21 published paths at their individual immutable commits. The scalar AS predecessor was fetched by its actual orphan blob solely for identity preservation; its new proof was **not read or used**. I also fetched and checked the 12 protected ancestor objects as identity records, without claiming their entire bodies or metadata were newly read in FP.

The following source texts were freshly read in full in this review: SHF75 (329 LF), NW (388), its complete review (273), GE (241), its complete canonical review (174), ID (260), its complete review (146), EH (235), OR (266), OR's entire self-review (20), and HC (40). One truncated GER display was repaired by reopening its exact missing interval before it was classified as complete. This is 11 complete source texts, 2372 LF; it is not a claim to have freshly read the author's whole 6084-LF source collection.

Fresh targeted readings were DX76 LF76–229; its review LF99–183 and 228–340; DO72 LF25–216 and its review LF93–147; SHF's review LF86–122 and 257–320; EHR LF1–30, 98–177 and 243–264; NG68 LF1–37 and 153–270; its review LF185–256; QT LF9–36 and 263–306; and QTR LF195–224. Heading inventories outside those ranges are not counted as full-body reading. Earlier complete personal readings and my own earlier complete review artifacts remain separately recorded in the source ledger.

In particular, I freshly fetched the actual raw DO/SHF/DX authors and their three raw complete reviews. For each of the six complete strings, removing exactly canonical LF3–4 reproduced the actual raw object byte for byte. Those adoption insertions do not modify the mathematics or create another review vote. The complete EH/GE canonical reviews' binding records were read in their stated scopes; I do not claim to have freshly fetched every underlying map, primary paper or checker.

The direct mathematical inputs are DO10/DO14, the explicitly rechecked SHF anisotropic and exterior-target bounds, NW's all-label finite current identities and mean bound, GE's actual static exponential tail, ID's complete marked-record and finite-hole passage, the algebraic first two native inequalities of EH15, and the retained initial native hitting theorem. Their primary ancestries retain their earlier recorded reading scopes. No new external primary theorem, numerical search, current-count cutoff, or mathematical program is used here. HC's complete unconditional analytic section is used; its ancestor's unrelated unproved labelled step is not imported.

## 3. Original law, physical marks and bounded operators (FP1–FP4)

The geometry is exactly the original ordered endpoint mixture
\[
 \frac{w_aw_bG(a,b)}V,
\]
followed by an independent sourced current of boundary \(a\triangle b\) and a vacuum current. \(C\) is their complete marked positive-union component. Repeated endpoints cancel parity sources, not physical root marks; an isolated repeated root remains. This is distinct from the later one-current marked-odd native geometry and from any vacancy or posterior-escort law.

ID10/ID13 apply with summable coefficients \(w_aw_b\), so this actual component is finite almost surely and its complete marked record has the required finite-box TV limit. This TV concerns finite marks, the complete marked component and its internal integer counts, not whole infinite current configurations. The spin/noise sample used in the original output is independent of that geometry.

Let \(K=\sqrt q\,G\sqrt q\). For a finite test vector, the strictly positive Schur vector \(\sqrt w\) obeys
\[
 (K\sqrt w)_i=\sqrt{w_i}(G*w)_i/\lambda\le\sqrt{w_i}.
\]
The absolute-value quadratic-form Schur argument and covariance positivity give \(0\preceq K\preceq I\), first on finite supports and then by density. A deleted free covariance enjoys the same bound by entrywise \(G_H\le G\); this does **not** assert Loewner positivity of \(G-G_H\).

The vector \(u_i=\sqrt{\lambda w_i}\) belongs to \(\ell^2\), \(Ku=\sqrt q\,Gw\), and \(u^*Ku=V>0\). Therefore \(v=K^{1/2}u\) has norm squared \(V\), and
\[
 A_D=K^{1/2}DK^{1/2},\qquad 0\preceq A_D\preceq MI.
\]
Its spectral measure relative to \(v/\sqrt V\) is a probability on \([0,M]\), including possible mass at zero. Multiplying the corresponding scalar spectral variable by an independent mean-one exponential indeed has Laplace transform \(H_R(sD)\). No invertibility of \(K\) is required.

## 4. Actual anisotropic degradation and the full chaos tail (FP6–FP8)

DO10/DO14 apply uniformly to each genuine finite free induced \(H_k\), with spins extended by zero at deleted sites, original \(q\), and any finite observer. Fix \(\beta>0\) once with \(\beta\le\alpha_0\le1/64\). The strong matched density has
\[
 \|\nu_{k,\beta I}-1\|_2^2\le\beta^3e_R,\qquad
 E\nu_{k,\beta I}^{-4}\le L_\beta^4,
\]
where \(e_R\) is uniformly bounded and vanishes on the stipulated branch. Inverse order four is allowed because \(4\alpha_0<1\); no uniform limit \(\beta\downarrow0\) is taken.

For \(0\le D\le tI\), \(t\le\beta/4\), the actual channel
\[
 Y_D=\sqrt{D/\beta}\,Y_{\beta I}+\sqrt{I-D/\beta}\,N'
\]
has precisely the prescribed signal and independent identity-covariance noise. The same kernel sends each domain's strong matched Gaussian reference to that domain's weak matched reference. After their respective whitenings,
\[
 M_k=C_k(D)^{-1/2}\sqrt{D/\beta}\,C_k(\beta I)^{1/2},
 \qquad \|M_k\|^2\le t(1+\beta)/\beta\le65/256<1/3.
\]
The reverse conditional reference mean is \(M_k^{\mathsf T}z\), not \(M_kz\). Testing the actual and reference joint measures against functions of the output proves the exact conditional-expectation density identity.

Jensen for \(x^{-4}\), followed by equality of the standard Gaussian reference marginals, transfers the inverse-fourth bound. The inverse-second bound follows from it. This includes zero multipliers without estimating their reciprocals.

Mean matching removes degree one, covariance matching removes degree two, and global spin flip removes every odd degree. The strong density therefore has a complete \(L^2\) expansion \(1+\sum_{n\ge4}f_n\). The non-symmetric Gaussian kernel preserves degree and contracts its norm by \(\|M_k\|^n\), as follows by singular-vector rotations and Hermite tensor action.

HC gives, for finite partial sums, the squared \(L^4\) bound by \(\sum 3^n\|T_{M_k}f_n\|_2^2\). Since \(3\|M_k\|^2<1\),
\[
 \sum_{n\ge4}3^n\|T_{M_k}f_n\|_2^2
 \le81\|M_k\|^8\sum_{n\ge4}\|f_n\|_2^2
 \le C_\beta t^4e_R.
\]
The same weighted estimate on tails proves \(L^4\) convergence to the actual \(L^2\) density. Thus FP8 treats the entire density, not just a fourth-degree polynomial. At \(D=0\) both outputs are pure noise.

## 5. Noncommuting Gaussian ratios and the true denominator (FP9–FP12)

For the two weighted covariances \(0\preceq K_k\preceq I\), their symmetric difference \(\mathcal B=K_0-K_1\) has norm at most one but need not be positive semidefinite. Therefore
\[
 \|C_1(D)-C_0(D)\|\le t,\qquad
 \|C_1(D)-C_0(D)\|_{\rm HS}^2\le t^2\Gamma_{H,I}.
\]
Whitening by \(C_0(D)\succeq I\) preserves these upper bounds. For
\(E=C_0^{-1/2}(C_1-C_0)C_0^{-1/2}\) and \(g=\operatorname{Tr}E^2\), the Gaussian ratio along \(I+sE\) has exact moments
\[
 E_\gamma h_s^p
 =\prod_j(1+se_j)^{(1-p)/2}(1-(p-1)se_j)^{-1/2}
 \le e^{C_pg},\quad p=6,8.
\]
All factors are positive for \(\|E\|\le1/32\). The logarithmic factor has zero constant and linear terms and bounded second derivative, so the estimate is dimension-free and uses the covariance difference only.

Differentiation gives \(h_s'=h_sL_s\) with
\[
 L_s=\tfrac12\{z^{\mathsf T}(I+sE)^{-1}E(I+sE)^{-1}z
                 -\operatorname{Tr}((I+sE)^{-1}E)\},
 \qquad E_\gamma L_s=-\tfrac s2\operatorname{Tr}((I+sE)^{-2}E^2).
\]
Only \(E\) and its own resolvent commute here. The centered quadratic term has \(L^8\) norm \(O(\sqrt g)\), while its mean is \(O(g)\). Minkowski and Hölder yield
\[
 \|h_1-1\|_4^2\le C(g+g^2)e^{Cg}
 \le Ct^2\Gamma_{H,I}e^{C_Gt^2\Gamma_{H,I}}.
\]
This checks the polynomial absorption and the sixth/eighth moments used in FP10.

In the same physical coordinates,
\[
 \chi^2(p_1\Vert p_0)
 =E_{g_0}\frac{[h(\nu_1-1)-(\nu_0-1)+(h-1)]^2}{\nu_0}.
\]
The non-original matched error requires the exact change of measure
\[
 E_{g_0}\frac{h^2(\nu_1-1)^2}{\nu_0}
 \le\|\nu_1-1\|_{L^4(g_1)}^2
       (E_{g_0}h^6)^{1/4}(E_{g_0}\nu_0^{-4})^{1/4}.
\]
Indeed the intermediate square root is \((E_{g_0}h^3\nu_0^{-2})^{1/2}\). The other two terms use inverse order two. Bounding the three-term square proves FP12 with the true denominator intact. Exchanging the two domains repeats the argument for the reverse divergence, without changing the external distribution of \(C\).

## 6. Original-current averaging and uniform near-zero strength (FP13)

NW and GE use the same ordered sourced-plus-vacuum probability and the same full \(q=w/\lambda\). For \(H\supset H_0(R)\), \(V_H\ge V/2\), and every finite observer, their proved input is
\[
 E[\Gamma1_{\{\Gamma>x\}}]\le Ce^{-cx},\qquad
 m:=E\Gamma\le C\sqrt{\delta_H}.
\]
I rechecked GE's weak-\(L^2\) construction and NW's repeated-label mean: \(E\Delta_C(i,j)\le F_{H,i}F_{H,j}/V_H\), with full pair probability \((w/W)^{\otimes2}\). The low spatial-kernel part costs \(O(1+\log L)\) deterministically and the high part costs \(O(L^{-1})\) in mean. Thus the exponential first-moment tail is genuinely an original-law estimate, not inferred from \(E\Gamma\) alone.

For \(0<\theta<c\), integrating \(\min(m,Ce^{-cx})\) gives
\[
 E[\Gamma e^{\theta\Gamma}]
 \le \frac{c}{c-\theta}C^{\theta/c}m^{1-\theta/c}.
\]
At \(m=0\), \(\Gamma=0\) almost surely. Choose \(t_*>0\) once with \(t_*\le\beta/4\) and \(C_Gt_*^2\le c/2\). Uniform boundedness of \(m\) then yields
\(E\Gamma e^{C_Gt^2\Gamma}\le C m^{1/2}\) and \(Ee^{C_Gt^2\Gamma}\le C\).
This proves both FP13 bounds by \(C_\beta(\delta_H^{1/4}+e_R)\), uniformly in \(D\le tI\) and \(0<t\le t_*\).

The outer threshold may depend on \(R\). At each fixed \(R\), summability of the original \(w\) gives \(V_H\to V\) and \(\delta_H\to\delta_R\). Only after that passage is \(\varepsilon_R=C_\beta(\delta_R^{1/4}+e_R)\to0\) used. Nothing here reselects SQ, changes the finite-current denominator to an infinite one prematurely, or assumes a rate for deficit collapse.

## 7. Fixed-\(R\) likelihood existence at every bounded profile (FP14–FP15)

The coarse fixed-scale step is sound and essential to the later exact identity at large fixed multipliers. In any finite observer the original and genuine deleted signals have mean zero and squared norm at most \(MQ_R^{\rm tot}\). Their mixture density satisfies
\[
 p(y)\ge\varphi_I(y)e^{-MQ_R^{\rm tot}/2},
 \qquad \int p^2/\varphi_I=E e^{\eta\cdot\eta'}\le e^{MQ_R^{\rm tot}}.
\]
Jensen proves the first inequality; an independent signal copy and Gaussian integration prove the second. Hence both orders obey
\[
 \int p_1^2/p_0,\quad\int p_0^2/p_1\le e^{3MQ_R^{\rm tot}/2}.
\]
The constant is independent of the observer and particular hole at this fixed \(R,M\). It is not a scale-uniform estimate and is never multiplied by a vanishing scale error.

For fixed \(I,R,D\), both quotient integrands also have a common integrable bound
\(\varphi_I(y)\exp(2\sqrt{MQ_I}|y|+MQ_I/2)\).
For every fixed finite \(C\), finite-hole free spin convergence gives pointwise convergence of the finite mixtures. Dominated convergence passes the density-square integrals. ID's full marked-record TV, then bounded convergence on the countable component space, passes their actual averages. This includes observables depending on the outer box; TV by itself would not have sufficed.

Define the two actual joint measures with common marginal \(\mathcal Q_R(dC)\), and reveal all of \(C\) before increasing the physical observer. The finite density ratios are mean-one likelihood martingales. The preceding bound makes each direction \(L^2\)-bounded, hence \(L^2\)-convergent. The limiting density has the prescribed actual finite cylinders and is therefore exactly the intended joint law. Repeating under the other base law gives mutual absolute continuity and identifies the conditional \(\Xi_C(D)\).

In the small range, use FP13 rather than the coarse bound in this same argument. This gives FP15. Every individual bounded deterministic array is constructed first; uniform constants then permit the displayed supremum. No infinite Gaussian sample is placed in \(\ell^2\), and finite whitenings are not mistaken for compatible infinite coordinates.

## 8. Exact complete-record current split and linear resolvent (FP16–FP20)

The normalized spin partition \(Z_A=2^{-|A|}\sum e^{\cdots}\) is the correct current normalization. With intrinsic ordered-source current weight \(W_{X_H}(C)\), the exact finite identities are
\[
 \operatorname{Var}_hX_H=\sum_CW_{X_H}(C)r_C(h)^2,\quad
 \mathcal Q_{R,H}(C)=W_{X_H}(C)a_C^2/V_H,\quad
 \frac{p_{C,D}}{p_{0,D}}=e^{M_{D|I}(C)/2}r_C(h)/a_C.
\]
NW's signed-field switching is an absolutely convergent algebraic identity. It introduces no signed-current probability. On \(I\cap C\) the alternative has zero signal, not a fair-spin signal; all of \(C\) is removed from the interaction graph, including its unobserved vertices.

Multiplication retains both partition squares and gives exactly
\[
 E\operatorname{Var}(X_H\mid Y_I)/V_H
 =E_{\mathcal Q_{R,H}}[e^{-M_{D|I}}\Xi_{C,I}(D)].
\]
At fixed \(R\), target truncation changes each prediction energy by at most
\(2W\sum_{i\notin J}w_i\). Finite target/observer mixture convergence followed by this tail bound passes the full target and \(V_H\to V\). Then observer exhaustion gives separate \(L^2\) convergence of predictors, \(L^1\) convergence of squared likelihood martingales, and bounded convergence of the damping. These facts pass the equality, not merely a one-sided Fatou estimate.

For the linear projection, the map \(a\mapsto\sum_i a_iY_{D,i}\) is defined in \(L^2\) on \(\ell^2\). Its covariance \(C_D=I+\sqrt D K\sqrt D\) lies between \(I\) and \((1+M)I\), so its range is closed and equals the closed finite-coordinate linear span. The target-output covariance is \(\sqrt D Ku\); minimizing gives the first FP18 formula. With \(B=\sqrt D K^{1/2}\),
\[
 I-B^*(I+BB^*)^{-1}B=(I+B^*B)^{-1}
\]
proves the second formula by multiplication, without commuting \(D,K\) or inverting \(K\).

The residual-minus-Laplace identity consequently is
\(H-L=(P_G-P_{\rm lin})/V+\mathcal E\).
Both summands are nonnegative: one is a difference of nested projection norms, the other a genuine likelihood variance.

Finally SHF22–25 apply to \(X/\sqrt V\), since its coefficient norm is
\(\sum_i(w_i/\sqrt V)^2/q_i=\lambda W/V\le c_0^{-1}\).
SHF handles targets outside the observer by positive auxiliary rates followed by a finite-mixture scalar-energy limit to zero. It does not evaluate a score on an unobserved target coordinate. Its cubic excess and FP15 prove the uniform FP20 estimates.

## 9. All-label weighted moments and the exact missing second mass (FP21–FP22)

NW21 includes \(i=j\). Because the deleted covariance is zero on \(C\),
\[
 B_C(i,i)=1_{\{i\in C\}},\qquad
 \mathcal Q_R(i\in C)=h_i^2/V.
\]
Contracting by the original \(q_if_i\) gives FP21. All repeated endpoint and observer labels survive.

For \(F=\operatorname{diag}(f_i)\), \(0\le F\le I\), the all-label quadratic identity gives
\[
 E M_F^2+E\Gamma_F
 =\frac{2}{V}\sum_{i,j}q_iq_jf_if_jh_iG(i,j)h_j
 =\frac{2}{V}\langle v,(K^{1/2}FK^{1/2})^2v\rangle.
\]
The matrix product is \(u^*KFKFKu\), not a commuted product. On the diagonal the visitation term and deletion-square term are equal, which checks the factor two.

The weights are nonnegative, so \(0\le\Gamma_F\le\Gamma\) entrywise. NW/GE supply \(E\Gamma\le C\sqrt{\delta_R}\). Fixed-\(R\) passage uses ID's complete component TV, the actual complement covariance at each fixed \(C\), and the deterministic bounds \(M_F\le Q_R^{\rm tot}\), \(\Gamma_F\le(Q_R^{\rm tot})^2\). Summable double sums and \(h_{H,i}\le\lambda\) pass the right side. These dominating constants are not asserted uniform in \(R\).

In particular \(EM_F\le1\) and \(EM_F^2\le2\). The proof correctly does not infer uniform integrability of squares from the latter bound alone.

## 10. Scalar-ray identification and the bad-profile quantifiers (FP23–FP25)

Fix any sequence of deterministic profiles \(F_R\) between zero and \(I\). The first-moment bound makes \(\mu_R=\operatorname{Law}(M_{F_R})\) tight. The associated spectral probabilities lie on compact \([0,1]\). Extract a joint weak subsequence \(\mu_R\Rightarrow\mu\), \(\nu_{R,F_R}\Rightarrow\nu\).

For every bounded continuous \(\phi\), the function
\(\kappa\mapsto E\phi(\kappa E_0)\) is bounded continuous even at zero. Thus the moving reference mixtures converge weakly to \(\rho=\operatorname{Law}(\Lambda E_0)\). FP20 for each fixed \(0<s<t_*\) implies equality of the Laplace transforms of \(\mu,\rho\) on this open interval.

This uniquely determines their laws. Around every \(a>0\), the series for \(e^{-(a+h)x}\) is absolutely dominated by \(e^{-(a-|h|)x}\le1\) for \(|h|<a\). The transforms are analytic there. Overlapping neighborhoods extend equality to all positive \(s\). After pushing \(x\) to \(e^{-x}\in(0,1]\), equality at positive integers and equality of total mass give all moments on compact \([0,1]\); polynomial approximation identifies the measures. Neither pushforward has mass at zero from an infinite value of \(x\). Hence \(\mu=\rho\).

The argument covers every chosen sequence \(F_R\), not merely discretizations of one fixed smooth profile. If the uniform bounded-Lipschitz conclusion failed, near-maximizing bad profiles would yield a subsequence with positive distance and then the common weak limit just proved, a contradiction. No measurability of a random supremum is needed: the profiles are deterministic choices. The extracted subsequences are proof devices and do not alter the prescribed SQ theorem.

Both Laplace transforms have derivative magnitude at most one by their common first-moment bound. Compactness of \(s_R\in[0,T]\) and this Lipschitz bound upgrade to uniformity in both profile and bounded scalar strength. Writing \(D=MF\) proves the first part of FP5. The case \(M=0\) is exactly \(H=L=1\), \(\Delta=\mathcal E=0\).

## 11. Uniform \(W_2\), homogeneous errors and finite joint transforms (FP26–FP29)

The reference second moment is \(2\int\kappa^2\,d\nu_{R,F}\). FP22 gives the exact difference
\[
 E_{\rho_{R,F}}x^2-E_{\mathcal Q_R}M_F^2
 =E\Gamma_F\longrightarrow0
\]
uniformly in \(F\). Along each common weak subsequence above, compactness of the spectral interval gives convergence of the reference second moment. The actual second moments consequently converge to the same finite limiting moment.

For a fixed cutoff \(A\), weak convergence passes \(\min(x^2,A^2)\). Subtracting it from convergent second moments bounds the limiting upper tail \(E(x^2-A^2)_+\), which tends to zero as \(A\to\infty\). The inequality
\(x^21_{\{x>\sqrt2A\}}\le2(x^2-A^2)_+\)
gives uniform integrability along the subsequence; finitely many initial terms are harmless. Reference squares are uniformly integrable under the coupling \(\Lambda E_0\le E_0\).

Quantile coupling then turns the common weak limit and these square tails into \(W_2\) convergence. The triangle inequality and the same deterministic bad-sequence argument make it uniform over \(F\le I\). Scaling \(M_F\) and its spectral mixture by fixed \(M\) proves the second part of FP5. No third or exponential moment of the actual mass is presumed.

For FP27, apply FP20 at \(t=\|D\|\) on \((0,t_*]\). On \([t_*,M]\) the normalized denominators are bounded below and FP5 suffices. The powers are respectively two for \(\mathcal E\) and three for \(\Delta\). This argument does not divide the native initial term by a vanishing precision.

For finitely many profiles, \(D_R(z)=\operatorname{diag}(\sum_jz_jf_{j,R})\) has a common finite ceiling on each compact set of nonnegative \(z\). Its mass is exactly \(\sum_jz_jm_{j,R}\) in the same single actual component. FP5 therefore proves FP29 uniformly on that compact set. Coordinate means \(Em_{j,R}\le L_j\) give vector tightness. Any actual vector weak limit has the limiting resolvent as its joint Laplace transform, if that resolvent is evaluated along the same subsequence. This proves no finite-\(R\) multivariate complete-monotonicity theorem and no final unique law without a specified resolvent limit.

## 12. The independent native experiment and its surviving boundary (FP30)

The native geometry \(U\) uses its own ordered source mixture and one sourced current. Its complete marked-odd set \(S(U)\), including repeated root marks, is independent jointly of \(C\) and of the new spin/noise sample. It is not the first color inside the sampled \(C\).

For a finite observer and fixed independent \(S\), the actual conditional field is a real signed field on the original ferromagnetic graph. The signed-field current hard-prediction comparison gives
\[
 J_{S,G}(D)/V
 \le E_{S,C}[1_{\{S\cap C\ne\varnothing\}}e^{-M_D}\Xi_C(D)]
 \le P(S\cap C\ne\varnothing)+\mathcal E_R(D).
\]
These are the algebraic first two inequalities of EH15 and NW16. They hold at every finite bounded precision with finite mixtures; no extension of EH's small-time escort differential inequality is being used.

The retained inside-record native comparison has \(1-h=sEa^2\), \(1-\rho=sE(ab)\), \(0<a\le b\le1\), \(0\le s\le1\). Cauchy–Schwarz gives \((1-\rho)^2\le1-h\); the \(s=0\) case has \(h=\rho=1\). Averaging with the original physical-meeting identity \(E\rho=\delta_R\) and Jensen gives \(P(S\cap C\ne\varnothing)\le2\delta_R-\delta_R^2\). This is the credited native hitting theorem, not a claim that small linear initial cost implies small hitting.

For the fixed-\(R\) passage, retain all metadata, truncate hard pins at fixed finite Gaussian observer, and pass actual finite spin mixtures and summable target tails. The finite-source complete-record/localization inputs keep the geometry law and its independence unchanged. Increase the hard-pin cutoff and then the Gaussian observer. Each prediction energy has its own \(L^2\) projection limit; their difference need not be monotone. Thus FP30 is valid for the specified complete actual experiment, and FP5 gives its uniform vanishing on bounded deterministic profiles.

The conclusion is an upper bound under the deficit-collapse hypothesis. It supplies neither a positive native lower bound nor a replacement of the native law by augmented current geometry.

## 13. OR credit, natural plane scope and final coverage

I read OR and its complete explicitly self-authored review. OR already states a full restricted occupation-measure Laplace functional, all fixed mixed moments and a single-test spectral mixture including a zero atom. Its hypotheses include one fixed envelope exponent \(3/2<a<2\), a specified off-diagonal limiting covariance and source potential, positive variance limit, and convergence with all mixed smooth moments to a specified Gaussian field. The source is compact and its calibration is the stated inverse susceptibility. It keeps the finite colored-source law.

FP does not depend on OR's proof or its ancestor/checker claims; this is a substantive scope and attribution comparison, not a new independent certification of OR. FP correctly preserves OR's stronger fixed-candidate limiting-measure conclusion and does not claim invention of the occupation-resolvent principle. Its own additional composition concerns the original full Gaussian bulk source, actual infinite current law, the same borderline SQ inputs and deficit hypothesis without a fixed limiting kernel, uniform deterministic profiles, actual posterior/damped errors and the moving scalar \(W_2\) approximation. AS's already frozen scalar mechanism is credited but fully re-proved where FP needs it; its manuscript and any later review are not premises or review votes here.

QT's exact specified compact plane norm satisfies \(\lambda_R^{\rm pl}\asymp\lambda_R/R\) on that same SQ. Writing natural precision \(\alpha\zeta(i/R)/\lambda_R^{\rm pl}\) as \(d_iq_i\) gives
\[
 d_i=\alpha\lambda_R\zeta(i/R)/(\lambda_R^{\rm pl}w_i),
 \qquad \|D_R\|\asymp_\zeta\alpha R.
\]
The fixed positive patch gives the lower size, and the compact support bounds \(w_i\) away from zero. This exceeds every fixed ceiling \(M\) at fixed positive natural-plane strength. A bounded-height shrinking support is allowed but remains at the original bulk precision. Increasing its height with \(R\), an inverse-thickness slab limit, and microscopic hard-plane recovery are not consequences of FP.

| FP coverage | Independent reconstruction |
|---|---|
| FP1–FP4 | Original normalization, actual pair-plus-vacuum geometry, physical collisions, Schur bound and noncommuting bounded operators |
| FP6–FP13 | Genuine free-domain matched inputs, anisotropic reverse-reference kernel, all-chaos \(L^4\), inverse fourth moment, true density denominator and same-law static tail averaging |
| FP14–FP20 | Fixed-scale coarse moment bound, complete current TV, two actual joint likelihood martingales, exact current/projection split, zero-rate exterior target and linear resolvent |
| FP21–FP26 and FP5 | Exact weighted all-label moments, arbitrary bad-profile sequences, scalar Laplace identification, compact-strength uniformity, square-tail control and \(W_2\) |
| FP27–FP29 | Correct homogeneous powers, bounded finite-profile joint Laplace approximation, moving spectral laws and retained lack of a final resolvent limit |
| FP30 and scope paragraphs | Same independent native record, all metadata and fixed-\(R\) cutoffs, original hitting term, OR credit, natural-plane height and remaining gaps |

**Final decision: PASS, no mandatory repair.** The author v1 is kept unchanged. The result does not prove unweighted actual chi-square decay at arbitrary large profiles, an all-profile high-strength tail when zeros are present, arbitrary nonlinear-target Gaussian-versus-linear recovery, positive Binder amplitude, all-real-scale field convergence, non-Gaussianity, or conformal covariance. The original goal remains open.

Only new review strings and their orphan Git blobs are created for this audit. Exact source identities, fresh/retained/identity-only reading scopes, historical roles and the whole-string storage protocol are bound in the companion records. No author or peer file, earlier frozen object, repository path/tree/commit/ref, or Forum record is modified.
