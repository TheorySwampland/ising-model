# A symmetric-resolvent reduction to actual total-odd collision mass

Research batch 39, 2026-10-08 UTC. Unit Ising 3.3.2. Revised mathematical contribution by root and frontier_intake. frontier_intake developed the initial smooth-source resolvent error and quadratic reduction. Root then supplied the reflection-symmetry cancellation, global Hessian refinement, deterministic total error and extension to every fixed moment. frontier_intake independently reconstructed and integrated that stronger argument here. The finite weighted exploration mechanism was proposed by root and reconstructed jointly in [WX](self-source-weighted-odd-exploration.md). The exponential-observer comparison reuses the published positive-source method. Neither contributor supplies this manuscript's [complete non-author review](review-self-source-odd-moment-reduction.md), by occupied_proof_review. The [source index](../input/batch39-source-index.json) preserves both actual raw versions, the substantive revision map, the separate canonical prose map and exact reading roles. The source-reading history below describes the author's investigations; root's additional bounded primary reading is separately recorded in that index. The first WQ raw and all other frozen manuscripts remain unchanged; the author revision changes mathematics, not only prose.

For the original same-source four-physical-mark collision law, write M_R for its full f_R-weighted component mass and O_R for the f_R-weighted vertices incident to odd total current. The new estimate is
\[
 \boxed{\quad
 E_{\widehat Q_R}[(M_R-121O_R)_+^2]
 \le C_f\{\chi_R/R+(1+\log R)^2\}
       =o(\chi_R^2).
 \quad}
 \tag{WQ1}
\]
There is also a reduction for every fixed real p>=1: the Lp norm of M_R is at most 121 times that of O_R plus C_{f,p}(R+1+log R)=o(chi_R), and the reverse inequality follows from O_R<=M_R. Thus their susceptibility-scale p-th-moment boundedness criteria are equivalent. At p=2 the published SB criterion also identifies the still-unproved finite-volume negative-part budget. The first moments are already controlled by the retained original-law first-moment theorem. For p>1 this note compares boundedness criteria without proving that the moments or the remaining budget are bounded; it supplies no positive odd-mass quantile and does not remove the original collision probability.

## 1. The unchanged source, law and normalizers

Use the critical free zero-field nearest-neighbor Ising state on Z^3. Fix nonzero f>=0 in C_c^infinity(R^3), f_R(x)=f(x/R), and choose z_0,r,m with f>=m on z_0+[-4r,4r]^3 and r,m>0. Put
\[
 \begin{gathered}
 X_R=\sum_x f_R(x)\sigma_x,\quad
 V_R=\langle X_R^2\rangle,\quad
 D_R=-\kappa_4(X_R)>0,\quad
 M_{4,R}=\langle X_R^4\rangle,\quad W_R=\sum_x f_R(x),\\
 \chi_R=\sum_{\|x\|_\infty\le R}G(x),\qquad
 h_R(x)=e^{-\|x-Rz_0\|_1/R}.
 \end{gathered}
 \tag{WQ2}
\]
The deterministic exponential observer h_R is nonnegative and summable, with sum h_R<=C R^3 uniformly in the possibly noninteger center Rz_0. It is not asserted to be smooth across its coordinate planes.

The original Q_R samples ordered physical marks a,b,c,d with probabilities f_R(a)f_R(b)f_R(c)f_R(d)G(a-b)G(c-d)/V_R^2 and independent currents with sources a triangle b and c triangle d. Let E_4 require all four marks to lie in one complete total-positive component K. Retain repeated physical occurrences even when their source parity cancels. Then
\[
 \widehat Q_R=Q_R(\,\cdot\mid E_4),\quad
 \delta_R=Q_R(E_4)=\frac{D_R}{2V_R^2},\quad
 M_R=\sum_{x\in K}f_R(x),\quad
 O_R=\sum_{x\in\mathcal B_K}f_R(x).
 \tag{WQ3}
\]
Here mathcal B_K consists of vertices incident to an edge with odd total multiplicity in k=n_1+n_2. The currents are the original two sourced currents. The odd set is neither the first current's native odd component nor an independently sampled one-pair-plus-vacuum object. Clearly 0<=O_R<=M_R.

All asymptotics below first exhaust finite free boxes at fixed real R, and only then let R tend to infinity. The adopted non-strict susceptibility bound is chi_R>=c R^(4/3), so R/chi_R tends to zero.

## 2. Positive-source fourth-root comparison and one mixed inequality

For a nonnegative summable lattice source a in the original infinite state, write
D(a)=-kappa_4(sum a_x sigma_x) and Q(a)=D(a)^(1/4). The published fixed-pair matrix proof FM gives
-kappa_4(sigma_i,sigma_j,r dot sigma,r dot sigma)>=0 for every fixed pair and signed direction r on a finite free graph. Contracting the fixed pair with nonnegative a_i a_j shows that the Hessian of the four-homogeneous polynomial D(a) is positive semidefinite on the nonnegative cone. Thus D is convex there. Its convex unit sublevel and four-homogeneity imply
\[
 Q(a+b)\le Q(a)+Q(b),\qquad Q(ca)=cQ(a)\ (c\ge0).
 \tag{WQ4}
\]
Monotonicity on this cone follows from the nonnegative fourth kernel. Translation invariance holds in the original infinite state. All these conclusions pass from finite graphs and finite sources to nonnegative l1 sources by fixed-source exhaustion and l1 continuity of the bounded spin sums and their first four moments. No signed-source norm assertion is used.

For completeness, if A=Q(a)>0 and B=Q(b)>0, convexity gives D((a+b)/(A+B))<=1 by expressing this point as the convex combination of a/A and b/B. This proves the triangle inequality; it is not the false general principle that the fourth root of any convex function is convex. The zero-source cases are immediate.

Let K_4(a,b,c,d)=-kappa_4(M_a,M_b,M_c,M_d). For D(a)>0, apply WQ4 to a+t b, t>=0, and differentiate at t=0+:
\[
 0\le K_4(a,a,a,b)
       \le D(a)^{3/4}D(b)^{1/4}.
 \tag{WQ5}
\]
Indeed the derivative of Q(a+t b) is K_4(a,a,a,b)/D(a)^(3/4). The cumulant is a continuous polynomial in t for l1 sources. This derivative comparison retains the same state and sources in all four slots.

Here is an explicit integer-translation cover for the observer h_R, so its lack of Schwartz smoothness causes no issue. For large R choose ell_R=floor(rR), with rR/2<=ell_R<=rR, and let z_R be the coordinatewise floor of Rz_0. Tile Z^3 by
C_j=z_R+ell_R j+{0,...,ell_R-1}^3, j in Z^3.
On C_j, the translated source f_R(. - ell_R j) is at least m, since its translated coordinates remain in the positive cube. Also
h_R(x)<=exp(3r+3) exp[-(r/2)||j||_1] on C_j.
Consequently, for c_j=m^(-1)exp(3r+3)exp[-(r/2)||j||_1],
\[
 h_R\le\sum_{j\in\mathbb Z^3}c_j f_R(\,\cdot-\ell_R j),
 \qquad \sum_j c_j\le C_f,\qquad
 D(h_R)^{1/4}\le C_f D_R^{1/4}.
 \tag{WQ6}
\]
The coordinate error in z_R is less than one, so the asserted positive-core inclusion holds for all sufficiently large real R. The upper exponential coefficient follows from
||x-Rz_0||_1>=ell_R||j||_1-3(ell_R+1).
The sum of translated sources converges in l1 at this fixed R because its total l1 norm is W_R sum c_j. Apply monotonicity, finite-sum Minkowski and then l1 continuity to obtain WQ6. Every translation is integer; no translation-invariant statement inside a random remainder is used.

## 3. A uniform potential and an actual exponential-observer mean

Set F_R(v)=sum_x f_R(x)G(v-x) and q_R(v)=-kappa_4(X_R,X_R,X_R,sigma_v)>=0. We need a bound for every hub v, not only hubs on source support:
\[
 \sup_{v\in\mathbb Z^3}F_R(v)\le C_f\chi_R.
 \tag{WQ7}
\]
A short retained-MMS derivation suffices. Choose A>=1 such that source support lies in Rz_0+[-AR,AR]^3. If ||v-Rz_0||_infinity<=2AR, all source displacements from v lie inside the centered 3AR cube, giving F_R(v)<=||f||_infinity chi_{3AR}<=C_f chi_R by fixed-dilation comparison. Otherwise every displacement has infinity norm greater than AR. MMS bounds its covariance by q(floor(AR)), where q(n)=G(ne_1) is nonincreasing. The retained shell comparison gives q(n)<=C chi_n/(n+1)^3. Since W_R<=C_f R^3 and chi_{AR}<=C_A chi_R, the same bound follows. The constants absorb integer rounding. This argument explicitly handles hubs arbitrarily far outside source support.

The actual original collision first-moment identity SC7a--7c, equivalently SM5--6, applies to a nonnegative hub observer. At fixed R extend it to h_R by finite hub truncation or the bounded full-component record passage. It gives
\[
 \begin{aligned}
 E_{\widehat Q_R}M_{h_R}(K)
 &\le\frac4{D_R}\sum_v h_R(v)F_R(v)q_R(v)\\
 &\le\frac{C_f\chi_R}{D_R}
                    K_4(f_R,f_R,f_R,h_R)
 \le C'_f\chi_R .
 \end{aligned}
 \tag{WQ8}
\]
The last inequality is WQ5--WQ6. Thus the denominator D_R is retained and canceled by a proved comparison of the mixed scalar deficit, not discarded.

For the infinite hub cutoff, all h_R-weighted spin sums are absolutely bounded at this fixed R. The mixed fourth moment and the hub sum therefore pass by l1 continuity. On finite boxes, one can alternatively bound each mixed fourth coefficient by a fixed multiple of W_R^3 and F by W_R, then use summability of h_R to pass the hub sum after local spin convergence. For current observables, M_h<=sum h_R gives a deterministic bound and the complete fixed-source record convergence passes its expectation. These facts justify WQ8 without changing the endpoint/current law or assuming a uniform joint scale/box limit.

This observer mean is obtained from published positive-source and same-law clearing inputs. No unpublished hard-window manuscript, one-pair weighted-clock lower tail or independent-source law is a premise.

## 4. Smooth-source version of the finite weighted exploration

Put A_f=||f||_infinity>0, w_R=f_R/A_f, p'=19/100, rho=19/20 and theta=1/4000. On the full lattice use the WX directed resolvent, now with 0<=w_R<=1 in place of an indicator:
g(v,a)=sum_{n>=0}(p')^n sum_{nonbacktracking v=v_0,...,v_n; first!=a}w_R(v_n).
Then g(v,a)=w_R(v)+p' sum_{u~v,u!=a}g(u,v), g<=20. Define
g_0(v)=w_R(v)+p' sum_{u~v}g(u,v)<=119/5<24 and
b_w(v)=w_R(v)+sum_{u~v}g(u,v).
By nonnegative summation, b_w<=121 and sum b_w=121 sum w_R.

Scale this vertex weight back to the original source:
\[
 b_f(v)=A_f b_w(v),\qquad
 \sum_v b_f(v)=121W_R,\qquad
 \lambda_f=\theta/A_f.
 \tag{WQ9}
\]
The function b_f is a deterministic linear function of f_R, with no current or source-law retuning.

The finite proof is retained explicitly. Use the auxiliary (S,empty) current law with the four original physical marks. Conditional on their tuple and the complete total odd edge set B, every unforced even edge has partial-revelation opening probability at most p=3/16. Explore the component of the first physical mark without preconditioning on E_4, assigning each newly discovered vertex its incoming g value and the root its g_0 value. Mark vertices when enqueued, process each once, and skip already discovered or missing neighbors.

At a non-B vertex the child mgf is at most exp(theta p' sum_child g), because
p(e^{theta g}-1)<=p theta g/(1-20theta)<=p' theta g
and p/(1-20theta)=75/398<19/100. The directed recursion offsets the processed reward w_R. At a B-incident vertex charge b_w; its reward plus all possible new child values minus b_w and the removed incoming value is at most the negative incoming value, pointwise. Thus the exponential of processed reward minus processed B charge plus queue potential is a nonnegative supermartingale. Finite termination yields its bound exp(24theta), including B empty and repeated physical marks.

Averaging over the auxiliary marks and B and then restricting to E_4 costs its exact reciprocal probability 2M_{4,H}/D_H. Its marked total-current law conditional on E_4 is the original law, by the incidence-coloring calculation retained in SO and WX. Hence the scaled estimate in the actual law is
\[
 E_{\widehat Q_R}e^{\lambda_f Z_R}
 \le e^{24\theta}\frac{2M_{4,R}}{D_R},
 \qquad
 Z_R:=M_R-\sum_{v\in\mathcal B_K}b_f(v).
 \tag{WQ10}
\]
To justify the already displayed infinite-law notation, prove the estimate in each finite H first. There,
-121W_R<=Z_R<=W_R,
uniformly in H. The complete finite root-component record, with internal categories 0, positive even and odd, determines the b_f sum; its fixed-source law converges in total variation, as in SO. The deterministic l1 identity in WQ9 makes the noncompact weight harmless. Pass the bounded exponential at fixed R and the finite spin normalizers, then let R vary.

The diagonal fourth-deficit bound and W_R<=C_f R^3 give
1<=2M_{4,R}/D_R<=C_f R^9.
With a_R=24A_f+lambda_f^(-1)log(2M_{4,R}/D_R)>=0, WQ10 implies
P_Qhat(Z_R>a_R+t)<=exp(-lambda_f t) for t>=0. Integrating this upper tail proves
\[
 E_{\widehat Q_R}(Z_R)_+^2
 \le a_R^2+\frac{2a_R}{\lambda_f}+\frac2{\lambda_f^2}
 \le C_f(1+\log R)^2.
 \tag{WQ11}
\]
The polynomial joining cost has entered logarithmically, and nowhere has the unknown original delta_R been replaced by a fixed positive probability.

## 5. A symmetric smooth-resolvent error

The resolvent has a useful convolution form. For each nonbacktracking path P of length ell>=1 starting at v, let v+P be its endpoint. The coefficient of this path in b_f is (p')^(ell-1), so
\[
 b_f(v)=f_R(v)+
 \sum_{\ell\ge1}(p')^{\ell-1}
       \sum_{P:\,|P|=\ell} f_R(v+P),\qquad
 \#\{P:|P|=\ell\}=6\cdot5^{\ell-1}.
 \tag{WQ12}
\]
The total coefficient is 1+6/(1-rho)=121, in agreement with WQ9. This identity includes paths that revisit a vertex after more than one step.

Reflect every step of a path about its starting point v. This involution P -> -P preserves its length, nonbacktracking property and coefficient in WQ12, and reverses its endpoint displacement u. Therefore, after subtracting 121 f_R(v), the path sum equals one half of the sum of
f_R(v+u)+f_R(v-u)-2f_R(v).
The kernel being paired is the full six-direction kernel of b_f, not a single directed g with a forbidden parent.

Compact support and smoothness give a global Hessian envelope for the continuous extension:
|partial_i partial_j f_R(y)|<=(C_f/R^2)exp[-||y-Rz_0||_1/R].
This follows because every second derivative of f is bounded and supported on a fixed compact set. The exact integral second-difference formula is
f_R(v+u)+f_R(v-u)-2f_R(v)
=integral_{-1}^1 (1-|t|) u^T Hess f_R(v+t u)u dt.
Since ||u||_1<=ell, its absolute value is at most
(C_f/R^2)ell^2 exp(ell/R)h_R(v).
Pairing and summing WQ12 thus gives
\[
 \begin{aligned}
 |b_f(v)-121f_R(v)|
 &\le \frac{3C_f}{R^2}h_R(v)
          \sum_{\ell\ge1}\ell^2\rho^{\ell-1}e^{\ell/R}\\
 &\le\frac{C'_f}{R^2}h_R(v)
 \qquad(R\ge R_0).
 \end{aligned}
 \tag{WQ13}
\]
Choose R_0 so that rho e^(1/R)<=39/40<1; the geometric second-moment sum is uniformly finite. The bound is global, including outside support and near its zero boundary; no derivative is divided by f_R(v). Finite-box edges do not break the reflection symmetry: b_f is always defined by the full-lattice series, while only the current exploration takes place inside H.

## 6. The quadratic estimate and exact remaining gate

On every actual complete K, WQ13 gives
\[
 (M_R-121O_R)_+
 \le (Z_R)_++\frac{C_f}{R^2}M_{h_R}(K).
 \tag{WQ14}
\]
The observer is nonnegative and deterministically bounded by C R^3. Its previously proved first moment WQ8 therefore yields
E M_h^2<=(sum h_R)E M_h<=C_f R^3 chi_R.
Squaring WQ14, using (a+b)^2<=2a^2+2b^2 and WQ11, gives WQ1: the observer contribution is R^(-4) times O(R^3 chi_R), hence O(chi_R/R).

This argument does not assume a second-moment estimate for M_h. It combines a coarse deterministic l1 ceiling with a same-law first-moment estimate; reflection cancellation makes the smooth-source resolvent error carry R^(-2). In particular, with
\[
 \tau_R=\left(C_f[\chi_R/R+(1+\log R)^2]\right)^{1/2},
 \qquad \tau_R/\chi_R\longrightarrow0,
\]
the L2 triangle inequality and O_R<=M_R imply
\[
 \|O_R\|_{L^2(\widehat Q_R)}
 \le\|M_R\|_{L^2(\widehat Q_R)}
 \le121\|O_R\|_{L^2(\widehat Q_R)}+\tau_R.
 \tag{WQ15}
\]
Thus the two susceptibility-normalized second moments are uniformly bounded on a real-scale tail if and only if one is. This is an equivalence of boundedness criteria, not asymptotic equality of the moments and not a proof that either is bounded.

To connect with the existing averaged-loss problem, preserve the exact SB14 outer-limit definition:
\[
 b_R^{\rm SB}:=
 \limsup_{H\uparrow\mathbb Z^3}
 \frac{(\mathfrak B_{f_R,H})^-}{D_{f_R,H}\chi_R^2}.
 \tag{WQ16}
\]
Here mathfrak B is the original finite-graph weighted vacuum squared-loss difference in SM/SB. It is not total parity B. No infinite-volume limit of the signed deletion summand is being assumed. The published SB15 states
6b_R^SB<=E_Qhat M_R^2/chi_R^2<=20C_f^2+6b_R^SB.
Together with WQ15 this gives the precise three-way equivalence
\[
 \boxed{\quad
 \sup_{R\ge R_0}b_R^{\rm SB}<\infty
 \ \Longleftrightarrow\
 \sup_{R\ge R_0}\frac{E_{\widehat Q_R}M_R^2}{\chi_R^2}<\infty
 \ \Longleftrightarrow\
 \sup_{R\ge R_0}\frac{E_{\widehat Q_R}O_R^2}{\chi_R^2}<\infty .
 \quad}
 \tag{WQ17}
\]
The scale threshold may be enlarged in either direction. Quantitatively,
6b_R^SB<=(121||O_R||_2/chi_R+tau_R/chi_R)^2,
while E O_R^2/chi_R^2<=20C_f^2+6b_R^SB. The new relation exposes actual total-odd mass as the remaining second-moment variable; it does not supply its upper bound.

WQ1 also gives the valid structural consequence
\[
 \widehat Q_R(M_R>121O_R+\varepsilon\chi_R)
 \le\frac{C_f}{\varepsilon^2}
       \left[\frac1{R\chi_R}
                   +\frac{(1+\log R)^2}{\chi_R^2}\right]
 \longrightarrow0
 \quad(\varepsilon>0\ {\rm fixed}).
 \tag{WQ18}
\]
No lower-tail estimate follows unless there is additional lower-tail information on M_R. If WQ17's unproved uniform budget were established, the retained full-component mean lower bound and Paley--Zygmund would give a positive conditional lower quantile for M_R; WQ18 would then transfer one to O_R. That premise is not proved by WQ18 or by a first moment alone.

### 6.1 Every fixed moment and a deterministic comparison error

The reflection estimate has a further consequence independent of the exponential-observer mean WQ8. Summing WQ13 over the full lattice gives
sum_v |b_f(v)-121 f_R(v)|<=C_f R,
since sum h_R<=C R^3. Therefore, on every actual K,
(M_R-121O_R)_+<=(Z_R)_++C_f R.
For any fixed real p>=1, WQ10--WQ11's exponential tail implies
||(Z_R)_+||_p<=a_R+Gamma(p+1)^(1/p)/lambda_f.
Indeed the positive part of Z_R-a_R has tail at most exp(-lambda_f t), whose p-th moment is Gamma(p+1)/lambda_f^p. The Lp triangle inequality consequently yields
\[
 \begin{gathered}
 \|(M_R-121O_R)_+\|_{L^p(\widehat Q_R)}
       \le C_{f,p}(R+1+\log R)=o(\chi_R),\\
 \|O_R\|_{L^p(\widehat Q_R)}
 \le\|M_R\|_{L^p(\widehat Q_R)}
 \le121\|O_R\|_{L^p(\widehat Q_R)}
                  +C_{f,p}(R+1+\log R).
 \end{gathered}
 \tag{WQ19}
\]
Here p is fixed before R grows. No p=infinity estimate or uniformity as p tends to infinity is asserted. The actual non-strict bound chi_R>=cR^(4/3) makes the deterministic additive term negligible.

For every fixed p>=1, uniform boundedness of E_Qhat M_R^p/chi_R^p on a real-scale tail is thus equivalent to that of E_Qhat O_R^p/chi_R^p. For p>1 the uniform bound itself remains unproved; p=1 is already controlled by the retained first-moment theorem. This all-fixed-p conclusion uses only the weighted exploration, reflection/Hessian estimate, deterministic l1 sum and retained susceptibility growth. It does not require WQ4--WQ8 or their positive-source scalar comparison. Those inputs remain necessary in this proof of the sharper quantitative L2 rate WQ1.

The same pointwise comparison gives a structural tail. For any fixed s>0 and all large R,
\[
 \widehat Q_R\!\left(
 M_R>121O_R+C_f R+C_{f,s}\log R
 \right)\le R^{-s}.
 \tag{WQ20}
\]
Apply WQ10 with t=s log R/lambda_f above a_R and absorb its O(1+log R) part. The two constants may be enlarged. The additive error is o(chi_R), but this is still a relation between two random masses, not a susceptibility-scale lower quantile. In particular it requires a separate lower-tail input for M_R before such a lower tail for O_R can be concluded.

Unconditioning every nonnegative observable still uses
E_QR[1_E4 A]=delta_R E_Qhat A.
In particular even a future conditional odd-mass second-moment budget would not by itself make delta_R positive uniformly in scale. The proposal does not import a one-pair mass law, replace source profiles, infer native capacity from total-odd mass, or close the original non-Gaussian conformal-limit problem.

## 7. Exact sources and actual reading scope

This is a genuine mathematical revision of the first WQ author text, which remains frozen at actual blob fc507e81314e0b877b0624f397946e3104cf9d70, 21,152 ASCII bytes / 273 LF, SHA-256 2389e6da0640e6f0198e5d6baaeddc453ca29d80f7d331c1f3e3bdca56bbc58f. That valid first-derivative proof gave the weaker quadratic error R chi_R and did not contain the all-fixed-p result. It has not been silently overwritten.

Root's subsequent complete reflection/Hessian/all-p proposal was actually fetched as blob f220985667c3a2bc683f154dc6d65835b764f80a, 2,872 ASCII bytes / 19 LF, SHA-256 d701bfe9959aaa351ed80c3bf1b598363070faf6eac65d2b61ab44f41687f242. Its byte and hash identities were independently checked. I read and reconstructed its full argument before revising WQ1, WQ13--WQ15, WQ18 and adding WQ19--WQ20. This contribution is explicitly root's; the unchanged positive-source and actual-law input proofs remain separately credited. Neither contributor's reconstruction is counted as the revised manuscript's non-author review.

The separately frozen WX author manuscript is actual Git blob 0eb10fe7c38d2d7dd369780d6ea7ca99247f4cbe, 26,572 ASCII bytes / 323 LF, SHA-256 c692913e0dfe41c3af36c092122f06efa435d8cfaa3b690286aaa110abde1178. It was saved under a prior one-object authorization and fetched back with exact full-string equality. Its separate non-author review was pending when the first WQ contribution was derived. WX has since been published at research commit 994eb50d57209c2b8093683e36805397c82ae1a6, with [canonical proof](self-source-weighted-odd-exploration.md) b3b0120663fcc0d70052790356d7f9bb1b4e3ac7 and [complete review](review-self-source-weighted-odd-exploration.md) d5e1c2427ebd7f9d47fc202b00560ac8fed64846. The weighted finite proof needed here is repeated in Section 4; no earlier pending review is represented as completed at that earlier date. Root proposed the WX exploration mechanism; the present writer is a contributor to it.

The following new published inputs were actually fetched at the exact objects identified from commit 26ebc3e8e93ce3faa28c11520a2e28e4aba868c7:

| Input and path | Git blob | UTF-8 bytes / LF | SHA-256 |
| --- | --- | --- | --- |
| PC: 3.3.1/work/positive-source-clock-and-defect-adoption.md | 3571a9631fc76917a80bf74ad92fb48e89237c91 | 12381 / 293 | f7c44e4cdaa8b8fe6e3a6ad11da616aa42fbce76fe639607e67eda2a3e3dc0aa |
| SD: own/work/schwartz-defect-tangent.md | 27ef8230523c78b41ca443801188119f90d42d78 | 20416 / 294 | 119352355451b4ae3c70dffff9f93532454b38445d1d94556b9e86f4b8eabf79 |
| FM: own/work/fourth-cumulant-matrix-and-field-comparison.md | 0737ca3d32e3fbb2078b86e61830b2560bdb92c7 | 18060 / 307 | 616be76c80f1fcdb409dd86d67d75ff69b19a467e8d2bd397c8f0fa03b26e93a |

Here 3.3.1 is research/critical-3d-ising-conformal-limit-gpt-6-astra-pro and own is research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2. The full returned texts were read; their UTF-8 bytes, LF counts, SHA-256 and Git blob identities were independently recomputed.

The adopted mathematical portions are PC1--PC2, SD2--SD8 and FM Sections 1 and 7. The fixed-pair Hessian, convex sublevel/Minkowski argument, positive-core integer tiling and l1 limiting steps were independently reconstructed. FM's primary Ding--Song--Sun arbitrary-real-field covariance inequality retains its stated prior audit; the primary paper was not freshly reopened in this investigation. No new certification of SD's all-order field or correction-kernel conclusions, PC's pair-law clock results, or FM's other field-comparison sections is claimed. None of those additional results is used.

The retained current-law input SO is published at 6ef008bd3519a0889e1ad87d9b856daa484a16bb, own/work/self-source-total-odd-occupation.md, actual canonical blob fe5f9d83bfc8a0b9c00ec1a26f246e1ae544a701, 24,186 bytes / 294 LF, SHA-256 34c099a14521cb9250e3de4ddf7e611354c96a01b5b11b690a316c31a300ed3a. Its complete actual canonical and raw-to-canonical binding were freshly read and compared during WX. The finite auxiliary law, exact normalizers and refined complete-record limit are used; SO's logarithmic lower conclusion is not.

For the original first-moment and negative-part interfaces, the actual published SB text is own/work/collision-mass-vacuum-square-remainder.md at 511bb633b9fea4a6377ec56cbca23174b99c7188, blob 858e202d49151814556553d45359d31920710184, 19,282 bytes / 258 LF, SHA-256 a5c07848a409b68c72ddd7ee82c1ba417df84c640c688fe0e987f818b2d65a09. It had been read completely; SB5--SB16, including the exact ordered finite masses and actual limsup criterion, were freshly reread and reconstructed here. Its finite clock input is retained with its independent existing proof, not inferred from the current exploration.

The exact EC, SC, SM, SG and MS source objects, paths and hashes are those recorded in WX Section 8 and SO Section 8. During WX, EC and SG were freshly read completely; SC's complete local loss derivation through 7c and MS Section 2 were freshly reread. Their source strings were rehashed exactly. Their proof roles here are, respectively, p_even<=3/16, actual collision occupation, repeated-mark normalization, non-strict chi growth and fixed-dilation susceptibility comparison. I authored SM and SO; these readings do not independently review my own older work.

The earlier unpublished hard-window contribution was mentioned during direction selection but its full persistent text was not verified in this investigation. It is not an input. WQ5--WQ8 provide the needed exponential-observer comparison directly from the published positive-source and original-law first-moment inputs.

No graph sampling, new numerical calibration, current-count truncation or Forum action was performed for this revised manuscript. The first WQ raw was previously saved and completely read back under a one-object preservation assignment; that authority ended. This distinct revised text was subsequently saved and fully read back as actual blob 05423dcf81ecbf66d66c6b6a760275769523a488, 25,685 ASCII bytes / 317 LF, SHA-256 8a9fce2d35be6f8706031f75109885f5c317cfd5a92aa43e62762a5b02d02f14. Its 17 exact substantive changes are separately preserved in actual record 9bee16dd9603c2a93481dcb93972e7f9b33c6146. The [complete review](review-self-source-odd-moment-reduction.md), [checks guide](../checks/README.md) and [source index](../input/batch39-source-index.json) distinguish revised mathematics, canonical prose edits, actual source readings and publication verification. The revision is a sharper quantitative and all-fixed-moment reduction of the remaining critical budget, not a proof that this budget or the original problem is solved.
