# A spatial fourth-moment budget for the full-target predictor

Ising 3.3.3. BW-v1. Author: /root/foundation_audit. 2026-10-09 UTC. This is a new candidate requiring complete nonauthor review. The original infinite critical free Ising law, full Gaussian source, original variance and actual Gaussian record are unchanged.

FUI pays the full-target predictor's random square under a joint omitted-variance/strength budget. For finite deterministic observers, this note replaces the strength cost by an actual spatial covariance cost. The new application covers all finite strengths in growing near-complete windows. The checkerboard finite-energy mechanism is the old LP10 argument; the Gaussian dilation comparison is old GW4; the variance-sensitive tail integral is FUI11–12. They are not new results here.

## 1. Original experiment and spatial budget

Use the critical homogeneous nearest-neighbor zero-field free state on \(\mathbb Z^3\). For every actual real \(R\ge1\), retain
\[
w_R(x)=e^{-|x|^2/(2R^2)},\quad
X=\sum_xw_R(x)\sigma_x,\quad V=EX^2,\quad
\lambda=(G*w_R)_0,\quad
\nu_x=w_R(x)/\lambda,\quad S_x=\sqrt{\nu_x}\sigma_x.
\tag{BW1}
\]
Here \(G(i-j)=E(\sigma_i\sigma_j)\) is the original infinite-state covariance. WS supplies \(K=\operatorname{Cov}(S)\preceq\mathrm{Id}\), \(V\asymp\lambda\sum w_R\), and \(\lambda\sum w_R/V\le\ell_*\). The finite observer \(I\subset\mathbb Z^3\) is deterministic. Its actual output is
\[
Z_I=\sqrt t\,S_I+N_I,\qquad 0\le t<\infty,
\tag{BW2}
\]
with standard independent Gaussian noise independent of the original spins. The notation \(I\) does not mean that the spin model has been restricted to the induced graph.

Let \(X_I=\sum_Iw_R\sigma\), \(X_o=X-X_I\), \(v=EX_o^2=r_IV\). Denote by \(\mathcal L^{\rm full}\) and \(\mathcal L^{\rm in}\) the orthogonal projections of \(X\) and \(X_I\) onto the closed linear span of these same outputs. Write \(p^{\rm full}=E(\mathcal L^{\rm full})^2\), and \(Q_{t,I}=E[X^2\mid Z_I]-V\). Their difference is FUI3's actual omitted-source projection:
\[
D=\mathcal L^{\rm full}-\mathcal L^{\rm in}
 =t b\cdot S_I+\sqrt t\,b\cdot N_I,\quad
b=(\mathrm{Id}+tK_I)^{-1}E[S_I X_o],\quad ED^2\le v.
\tag{BW3}
\]
Every coefficient is deterministic. At \(t=0\), or if \(v=0\), \(D=0\).

Define an unweighted spin covariance row sum and its calibrated cost:
\[
B_I=\max_{i\in I}\sum_{j\in I}G(i-j),\qquad
c_\beta=\tfrac12\operatorname{sech}^2(6\beta_c),\qquad
q_I=\max\{1,B_I/c_\beta\}.
\tag{BW4}
\]
Set \(B_\varnothing=0\), \(q_\varnothing=1\). For nonempty \(I\), \(B_I\ge1\). These are deterministic numbers from the same original covariance, independent of \(t\). The fixed-radius new estimate is
\[
\boxed{\quad
\sup_{0\le t<\infty}\frac{ED_{t,I}^4}{V^2}
\le16r_I^2q_I\log(eq_I).
\quad}\tag{BW5}
\]
No deficit-collapse hypothesis is needed for BW5.

For the scale conclusion, use exactly the already specified UT/PAT/NC/NQ SQ radii \(R=\lfloor n/16\rfloor\) and the same stipulated branch \(\delta_R=-\kappa_4(X)/(2V^2)\to0\). No existence of that branch is asserted. Let \(a_R(\epsilon)\) be NQ18's old supported-square error, so \(a_R(\epsilon_R)\to0\) for every prescribed \(\epsilon_R\to0\). For nonnegative deterministic budgets define
\[
\mathcal B_R(\epsilon,\eta)=
\{I\subset\mathbb Z^3\text{ finite deterministic}:
r_I\le\epsilon,\quad r_I^2q_I\log(eq_I)\le\eta\}.
\tag{BW6}
\]
Then
\[
\boxed{\quad
\sup_{\substack{I\in\mathcal B_R(\epsilon,\eta)\\0\le t<\infty}}
\frac{E|Q_{t,I}-[(\mathcal L^{\rm full}_{t,I})^2-p^{\rm full}_{t,I}]|^2}{V^2}
\le2a_R(\epsilon)+C_{\ell_*}(\sqrt\eta+\eta).
\quad}\tag{BW7}
\]
An empty supremum is interpreted as zero. In particular the error vanishes if \(\epsilon_R,\eta_R\to0\) on that same branch. This is a spatially restricted all-finite-strength conclusion, not the unrestricted near-complete theorem.

## 2. Old checkerboard positivity and the actual signed MGF

The following reconstruction is the old LP10 finite-energy proof, with its support allowed in all of \(\mathbb Z^3\) rather than only a plane. For a finite real coefficient vector \(a\), condition on every spin except the even checkerboard sites in its support. The remaining sites are mutually nonadjacent. Their conditional spins are independent, and each conditional field has absolute value at most \(6\beta_c\). The law of total variance therefore gives
\[
\operatorname{Var}\Big(\sum_i a_i\sigma_i\Big)
\ge\operatorname{sech}^2(6\beta_c)\sum_{i\ {\rm even}}a_i^2.
\]
Do the same with the odd sites and add the inequalities:
\[
G_I\succeq c_\beta\mathrm{Id},\qquad
a^\top G_Ia\ge c_\beta\|a\|_2^2.
\tag{BW8}
\]
This is the original zero-field marginal covariance, not an arbitrary tilted covariance. The calculation holds in genuine finite free boxes with the same constant and directly by finite-set DLR conditioning in the infinite state. It does not assume inverse-M signs or positivity of regression coefficients.

The inherited DSS/FKG mechanism of AE10–11/NQ12 also gives the more explicit unweighted signed bound
\[
E e^{z\sum_{i\in I}a_i\sigma_i}
\le
\exp\{\tfrac12z^2\,|a|^\top G_I|a|\}
\le
\exp\{\tfrac12z^2 B_I\|a\|_2^2\}.
\tag{BW9}
\]
To check its scope, first work in a true finite free box and differentiate the log-MGF twice along the real field \(za\). FKG makes its covariance entries nonnegative and the adopted finite-field DSS comparison bounds each entry by the zero-field entry. Hence the signed quadratic form is bounded above by the quadratic form with absolute coefficients and the zero-field covariance. Its row sum bounds its operator norm. Integrating from zero, with zero initial mean, proves BW9 for either sign of \(z\); a fixed finite support passes to the prescribed free-state limit. This is entrywise comparison followed by a norm estimate. No Loewner claim \(\operatorname{Cov}_h(\sigma)\preceq G_I\) is used.

Together BW8–9 imply, for every deterministic signed finite spin sum \(Y=a\cdot\sigma_I\), the valid geometry-dependent bound
\[
Ee^{zY}\le
\exp\{\tfrac12z^2(B_I/c_\beta)\operatorname{Var}(Y)\}.
\tag{BW10}
\]
The factor \(B_I/c_\beta\) is kept. Thus BW10 does not assert covariance-relative signed subGaussian domination with a uniform constant over growing windows.

## 3. The full-target projection, uniformly in strength

In BW3 let \(A=t\sum_I b_i\sqrt{\nu_i}\sigma_i\) and \(N=\sqrt t\,b\cdot N_I\). The two terms are centered and independent. Write \(v_s=EA^2\) and \(v_n=EN^2=t\|b\|_2^2\). The true orthogonal-projection contraction supplies
\[
v_s+v_n=ED^2\le v .
\tag{BW11}
\]
BW10 applies to the actual, possibly signed signal coefficients \(t b_i\sqrt{\nu_i}\). The Gaussian noise has exact proxy \(v_n\). Multiplication of their MGFs, followed by BW11, gives
\[
Ee^{zD}\le
\exp\{\tfrac12z^2[(B_I/c_\beta)v_s+v_n]\}
\le\exp\{\tfrac12z^2q_Iv\}.
\tag{BW12}
\]
There is no lower bound on \(\min_I\nu_i\) in this argument, and no replacement of the actual signal variance by an observation-dimension trace. The separation of signal and noise is legitimate because their coefficients are deterministic. Arbitrarily large finite \(t\) is allowed.

Apply the already proved FUI11–12 lemma to \(Y=D\): \(EY^2\le v\), and its MGF proxy is \(vq_I\) with \(q_I\ge1\). The two actual tail bounds are \(P(Y^2>s)\le v/s\) and \(P(Y^2>s)\le2e^{-s/(2vq_I)}\). Splitting \(2\int_0^\infty sP(Y^2>s)\,ds\) at \(4vq_I\log(eq_I)\) gives
\[
ED^4\le(8+48/e^2)v^2q_I\log(eq_I)
\le16v^2q_I\log(eq_I).
\tag{BW13}
\]
This repeats the credited FUI tail computation only to specify its inputs. If \(v=0\), the zero projection proves the claim directly. It proves BW5.

On BW6, BW5 pays \(E|D/\sqrt V|^4\le16\eta\). NQ13 gives the uniform fourth moment of \(\mathcal L^{\rm in}/\sqrt V\). The exact same-record identity is
\[
[(\mathcal L^{\rm full})^2-p^{\rm full}]
-[(\mathcal L^{\rm in})^2-p^{\rm in}]
=2\mathcal L^{\rm in}D+D^2-E[2\mathcal L^{\rm in}D+D^2].
\tag{BW14}
\]
Centering contracts \(L^2\). Hölder bounds its normalized \(L^2\) norm by \(C_{\ell_*}\eta^{1/4}+4\sqrt\eta\). Its squared norm is at most \(C_{\ell_*}(\sqrt\eta+\eta)\). Add NQ18's old supported-square error and use the two-term squared-norm inequality to obtain BW7. This is the same paid composition as FUI13–14, now with a spatial budget valid at all strengths.

NQ7's already paid scalar full-target energy comparison consequently gives
\[
\sup_{\substack{I\in\mathcal B_R(\epsilon_R,\eta_R)\\t<\infty}}
|\kappa_4(\mathcal L^{\rm full}_{t,I})|/V^2\longrightarrow0
\quad(\epsilon_R,\eta_R\to0).
\tag{BW15}
\]
Indeed BW7 identifies the \(L^2\) norm of the centered full square with that of \(Q\), while \(EQ^2/V^2\le2\) is already known. Subtract the old scalar comparison with \(2(p^{\rm full}/V)^2\). The resulting difference is the displayed fourth cumulant. This is not a new proof of NQ's scalar energy theorem or an inference from second moments alone.

## 4. Paying the spatial budget with Gaussian windows

Use the actual critical infrared bound already recorded in UT1,
\(G(z)\le C_{\rm IR}/(1+|z|_\infty)\). If a finite observer has Euclidean diameter at most \(L\), every row displacement has sup-norm at most \(L\). The shell with sup-norm \(n\ge1\) has \(24n^2+2\) sites, while the zero shell has one. Therefore
\[
B_I\le C_{\rm IR}'(1+L^2),\qquad
q_I\le C_\beta'(1+L^2).
\tag{BW16}
\]
Here \(C_\beta'\) also includes the fixed infrared constant. No pointwise lower correlation bound or covariance exponent beyond that inherited upper bound is needed. The fixed-radius BW5–13 itself does not need infrared decay.

The omitted variance has a useful two-source tail bound using only old GW4. Suppose \(I\) contains every lattice site with \(|x|\le MR\). For any fixed \(a\in(0,1)\), pointwise
\[
0\le w_R(x)1_{I^c}(x)
\le e^{-(1-a)M^2/2}\,w_{R/\sqrt a}(x).
\]
Nonnegative original covariance entries permit comparison in both source slots. The exact old Gaussian dilation \(V_{bR}\le b^6V_R\), valid for all real \(R>0,b\ge1\), gives
\[
\boxed{\quad
r_I\le a^{-3}e^{-(1-a)M^2}.
\quad}\tag{BW17}
\]
For clarity, GW4 is a variance comparison within the same homogeneous infinite state: the positive torus spectral measure of \(G\) and Poisson summation give \(0<\widehat w_{bR}\le b^3\widehat w_R\); squaring and integrating gives \(V_{bR}\le b^6V_R\). The wider Gaussian is only a deterministic upper comparator, not a changed target or normalization. This argument does not assume a corresponding comparison in an arbitrary finite free box or a deleted graph.

Fix constants \(A>1\) and \(C_0\ge1\), and put
\[
M_R=\sqrt{A\log(e+R)},\qquad
\mathscr W_R=
\{I:\ B(0,M_RR)\cap\mathbb Z^3\subset I
\subset B(0,C_0M_RR)\cap\mathbb Z^3\}.
\tag{BW18}
\]
Either convention for the outer sphere is harmless; the inner ball is included as written. Every set is finite and deterministic, and the family may contain nonradial sets, disconnected additions or holes outside the inner ball. The physical window radius grows logarithmically; this is not a claim for windows bounded by one fixed multiple of \(R\).

Choose \(a=(A-1)/(2A)\in(0,1)\) in BW17. Since \(2A(1-a)=A+1\), BW16–17 imply, uniformly over \(\mathscr W_R\),
\[
\begin{split}
r_I&\le C_A(e+R)^{-(A+1)/2}=:\epsilon_R,\\
r_I^2q_I\log(eq_I)
&\le C_{A,C_0,\beta,{\rm IR}}
(e+R)^{1-A}[\log(e+R)]^2=:\eta_R.
\end{split}\tag{BW19}
\]
Both budgets tend to zero. To see the second bound explicitly, the squared diameter is at most \(4C_0^2 A R^2\log(e+R)\), and the logarithm of its constant multiple is at most \(C_{A,C_0,\beta,{\rm IR}}\log(e+R)\). Multiplying these by \(\epsilon_R^2\) gives the stated power and two logarithms. The constants may depend on the fixed \(A>1\); no uniform assertion as \(A\downarrow1\) is made.

Thus on the same stipulated SQ collapse branch,
\[
\boxed{\quad
\sup_{\substack{I\in\mathscr W_R\\0\le t<\infty}}
\frac{E|Q_{t,I}-[(\mathcal L^{\rm full}_{t,I})^2-p^{\rm full}_{t,I}]|^2}{V^2}
\longrightarrow0 .
\quad}\tag{BW20}
\]
The analogous uniform fourth-cumulant conclusion follows from BW15. This supplies a nonempty geometric family at every radius; it does not impose a new rate on \(\delta_R\). The covariance, missing variance, targets, and records in the theorem are all original ones.

## 5. Limits, attribution and exact remaining scope

The finite-energy and signed-MGF steps are proved first for finite coefficient support and genuine free outer boxes. For a fixed \(R\), finite observer \(I\) and finite \(t\), pass to the prescribed free-state marginal. Restore the complete summable Gaussian source in that state; its deterministic tail controls every fixed moment used for source covariances. The finite output covariance \(\mathrm{Id}+tK_I\) is coercive, so the actual normal-equation coefficients pass without a lower bound on the source-scaled \(K_I\). Equivalently BW3 is defined directly in the original infinite state after those source limits. The unweighted DLR argument proves BW8 there.

No spatial, strong-observation or large-\(R\) limit is taken during a finite-free-box estimate. In particular the spatial infrared and GW4 comparisons are invoked only for the homogeneous infinite state. The estimates subsequently hold for every finite \(I,t\) with uniform constants, so deterministic suprema may be taken. The scale limit is along the same SQ collapse branch after the preceding constructions. There is no interchange of a growing observer with a finite-box limit, no \(t=\infty\) experiment, and no expectation of a pathwise supremum.

The old references have distinct roles. LP10 supplies checkerboard covariance positivity; its plane Fourier/Riesz assumptions and later projection theorems are not used. AE/NQ supply the finite-field signed MGF mechanism, actual supported-predictor moments and same-SQ all-strength supported-square theorem. FUI supplies the variance-sensitive tail integral and square-composition mechanism, whose new inputs here are paid by BW8–12. WS calibrates the original complete source. GW4 supplies the exact all-real positive-spectral Gaussian dilation; its stronger critical dilation and cumulant propagation theorems are unnecessary here. UT1 is used at its recorded infrared and original scale-family scope.

The new deduction is the strength-independent spatial cost for the true full-target projection, followed by its explicit Gaussian-window payment. Root assigned the research direction and received progress formulas but supplied no proof seed or repair. Foundation authored AE/NQ and coauthored NC, and independently reviewed FUI; these ancestor roles are disclosed rather than converted into independent votes on this new paper. Transport was designated as this successor's nonauthor reviewer and received only old-source navigation before its own preparation freeze. No candidate proof was sent to it in that preparation phase.

The source ledger records fresh, retained and selected reading. The local bounded search identified LP10 as an existing mechanism. Selected old smooth-record sufficiency and sparse-mask passages did not state this spatial all-strength fourth-moment payment; that limited check is not a claim of whole-repository absence or priority. All units have equal evidentiary standing.

Without BW6 or another paid spatial condition, unrestricted near-complete full-target fourth-moment/UI remains open. BW20 does not give arbitrary infinite observers, adaptive windows, physical allocation-quotient disappearance, a general BSC even budget, a positive critical non-Gaussian amplitude, a new scale sequence, a fixed-power field limit or conformal covariance. The original research problem remains open.

Zero mathematical programs, simulations, numerical scans or received helpers were executed. Only self-authored source-identity/copy and freeze metadata operations were run through uv. All files are new scratch objects; old packets, the repository, peers and the remote are unchanged.
