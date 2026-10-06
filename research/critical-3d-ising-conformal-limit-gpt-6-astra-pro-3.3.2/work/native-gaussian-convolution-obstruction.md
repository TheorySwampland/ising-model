# Gaussian convolution can increase the normalized fourth deficit in the prescribed critical state

Research date: 2026-10-06 UTC. Independent Ising unit 3.3.2, radial branch, batch 16. Mathematical checkpoint: ddff5bbf64b1068af6b1abfe727342a64bf02927; the own-unit source versions used below are those of publication bfe620bfd789c0d0b9aac7b5f316db4e8df96658. This is a complete new proof submitted for independent review. The original fixed pure-power, full-sequence, non-Gaussian conformal-field proposition remains open.

All expectations in this note use the original infinite-volume free, zero-field, homogeneous nearest-neighbor Ising state on \(\mathbb Z^3\) at \(\beta_c\). Couplings, temperature, state, and lattice are never changed. The construction varies deterministic nonnegative source coefficients. It proves that a source-uniform normalized Gaussian-convolution monotonicity mechanism is false even in this exact state. It does not decide monotonicity along the single origin-centered Gaussian source, nor along one fixed macroscopic source shape.

## 1. Notation and exact inputs

For a nonzero nonnegative \(f\in\ell^1(\mathbb Z^3)\), write

\[
S_f=\sum_xf(x)\sigma_x,\qquad V(f)=\langle S_f^2\rangle,\qquad
Q(f)=-\kappa_4(S_f,S_f,S_f,S_f),\qquad
B(f)=Q(f)/V(f)^2,\qquad Y_f=S_f/\sqrt{V(f)}.
\tag{GC1}
\]

The raw connected kernel is

\[
K_4(x_1,x_2,x_3,x_4)
=-\kappa_4(\sigma_{x_1},\sigma_{x_2},\sigma_{x_3},\sigma_{x_4})\ge0.
\tag{GC2}
\]

It is translation invariant and symmetric, and remains nonnegative when marks coincide. Consequently \(0\le f\le g\) implies \(Q(f)\le Q(g)\). Positivity of \(G\) similarly gives monotonicity of \(V\) on the nonnegative cone. These are raw comparisons; division by the respective variances is not part of either statement.

Set

\[
w_R(x)=e^{-|x|^2/(2R^2)},\quad W_R=\sum_xw_R(x),\quad
P_R=w_R/W_R,\quad V_R=V(w_R),\quad B_R=B(w_R).
\tag{GC3}
\]

The proof uses the actual-model infrared bound \(G(x)\le C/(1+|x|_\infty)\), \(G(0)=1\), translation invariance, \(K_4\ge0\), ordinary Ising pairing, the scalar weighted Lee–Yang product, and the retained strict lower estimate

\[
R^{3/4}\log(2+R)B_R\longrightarrow\infty
\qquad(R\to\infty).
\tag{GC4}
\]

The complete own proofs native-path-capacity-anchor.md and weighted-radial-moment-growth.md, their complete independent reviews review-native-path-capacity.md and review-weighted-radial-moment-growth.md, and the complete finite adoption reconstruction review-native-collision-and-occupation.md were freshly read. The capacity proof uses one native odd component and one independent full-domain augmented component with unchanged finite normalizations; it then passes only spin moments at a fixed source scale. The weighted proof keeps the unsquared Duminil-Copin–Panis denominator and the one-constant all-ratio infrared comparison. These proofs establish (GC4) for this Gaussian on all real scales. No positive limiting Binder defect is assumed.

The current definition, switching, and four-point sign are retained from Aizenman–Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), §§3.1–3.2. The infrared and sliding inputs of the retained lower-bound proof have their original scope in §§5.1–5.3 of that paper. The other primary lower-bound input is Duminil-Copin–Panis, [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2), Theorem 1.3, equation (1.13). The scalar canonical product and its finite-source/infinite-state passage were freshly read in the complete own lee-yang-coordinates.md. Actual fresh primary reading scopes are stated in the source ledger; no entire deep input paper is claimed newly reproved.

## 2. Elementary Gaussian comparison without an exponent

For every \(R\ge1\), lattice Gaussian sums obey

\[
cR^3\le W_R\le CR^3,\qquad
cR^3\le\sum_{y\in\mathbb Z^3}e^{-|y-a|^2/R^2}\le CR^3
\quad(a\in\mathbb R^3).
\tag{GC5}
\]

The lower bound retains the lattice points in a cube of side comparable to \(R\) about \(a\); a smaller constant covers \(1\le R\le2\). The upper bound follows from shells of width \(R\). Both constants are independent of the shift.

Completing the square gives the exact identity

\[
(w_R*w_R)(x)=w_{\sqrt2R}(x)\sum_y e^{-|y-x/2|^2/R^2}.
\tag{GC6}
\]

Hence \(w_{\sqrt2R}\le CR^{-3}(w_R*w_R)\). Use the covariance norm \(\|f\|_G=\sqrt{V(f)}\). Countable Minkowski and integer stationarity imply

\[
\|w_R*w_R\|_G
\le\sum_yw_R(y)\|w_R(\cdot-y)\|_G
=W_R\|w_R\|_G.
\]

All sums converge absolutely; countable Minkowski follows from finite sums and their \(\ell^1\) limit. Positivity and (GC5), applied twice, give

\[
V_{2R}\le CV_R.
\tag{GC7}
\]

This fixed-ratio estimate uses neither an exponent nor regular variation. Also

\[
V_R\le CR^5.
\tag{GC8}
\]

Indeed (GC6) gives \(V_R\le CR^3\sum_zG(z)e^{-|z|^2/(4R^2)}\). The radius-\(k\) shell has at most \(C(k+1)^2\) vertices, and the infrared bound gives \(G\le C/(k+1)\). The remaining radial Gaussian sum is at most \(CR^2\).

## 3. A sparse source and an exact collision budget

Fix an integer \(D\ge2\). Put \(\Lambda_D=[-D,D]^3\cap\mathbb Z^3\), \(L_D=(2D+1)^3\), and

\[
p_D(x)=L_D^{-1}\mathbf1_{\Lambda_D}(x).
\]

Draw \(X_1,\ldots,X_n\) independently with law \(p_D\), using randomness only to prove existence of a deterministic source. Set

\[
g=\sum_{i=1}^n\delta_{X_i}.
\tag{GC9}
\]

Repeated sampled positions contribute their positive integer multiplicities. No distinctness conditioning is made. Positivity and the diagonal give \(V(g)\ge n\).

Let \(n_{[r]}=n(n-1)\cdots(n-r+1)\), with value zero for \(r>n\), and define

\[
c_1=\sum_{x,y}p_D(x)p_D(y)G(x-y),\qquad
c_2=\sum_{x,y}p_D(x)p_D(y)G(x-y)^2,
\]
\[
c_3=\sum_xp_D(x)\left(\sum_yp_D(y)G(x-y)\right)^2.
\tag{GC10}
\]

Multilinearity and the partition of the four *sample indices* give the exact identity

\[
\boxed{
\mathbb E_XQ(g)=2n+8n_{[2]}c_1+6n_{[2]}c_2
+12n_{[3]}c_3+n_{[4]}Q(p_D).
}
\tag{GC11}
\]

Here are all five cases. Four equal indices have \(n\) choices and \(K_4(x,x,x,x)=2\). A triple and singleton have \(4n_{[2]}\) choices and \(K_4(x,x,x,y)=2G(x-y)\). Two pairs have \(3n_{[2]}\) choices and \(K_4(x,x,y,y)=2G(x-y)^2\). One pair and two singletons have \(6n_{[3]}\) choices and \(K_4(x,x,y,z)=2G(x-y)G(x-z)\). Four different sample indices have \(n_{[4]}\) choices and yield \(Q(p_D)\). Each displayed spin identity follows directly from \(\sigma_x^2=1\) in the cumulant formula. It remains valid if distinct sample indices happen to occupy the same site. Thus every physical-site collision is included exactly.

For \(x\in\Lambda_D\), the infrared bound and a radius-\(2D\) displacement sum give

\[
\sum_yp_D(y)G(x-y)\le C/D,\qquad
\sum_yp_D(y)G(x-y)^2\le C/D^2.
\tag{GC12}
\]

The diagonal is included in both shell sums. It follows that \(c_1\le C/D\) and \(c_2,c_3\le C/D^2\). Since \(w_D\ge e^{-3/2}\) on \(\Lambda_D\),

\[
p_D\le CD^{-3}w_D,\qquad
Q(p_D)\le CD^{-12}Q(w_D)
=CD^{-12}B_DV_D^2\le CB_D/D^2.
\tag{GC13}
\]

The first fourth-form comparison uses (GC2), and the last uses (GC8). Because \(B(g)\le Q(g)/n^2\), (GC11)–(GC13) prove

\[
\boxed{
\mathbb E_XB(g)\le C\left[
\frac1n+\frac1D+\frac n{D^2}+\frac{n^2}{D^2}B_D
\right].
}
\tag{GC14}
\]

This is an analytical probabilistic-method calculation on a specified finite sample space. No numerical sample or Ising configuration is used. At least one deterministic list obeys the same upper bound. For a precise deterministic choice, define \(g_D\) from the lexicographically first minimizer of \(B(g)\) over \(\Lambda_D^n\). This definition does not claim that those exact critical moments have been evaluated computationally.

## 4. A uniform output bound after genuine Gaussian convolution

For any deterministic list in \(\Lambda_D^n\), including lists with repeats, set

\[
h=P_{2D}*g.
\tag{GC15}
\]

The convolution changes only source coefficients. For \(y\in\Lambda_D\), \(|x-y|^2\le2|x|^2+2|y|^2\) and (GC5) give

\[
P_{2D}(x-y)\ge cD^{-3}
e^{-|x|^2/(4D^2)}e^{-|y|^2/(4D^2)}
\ge cD^{-3}w_D(x).
\]

Consequently

\[
h(x)\ge cnD^{-3}w_D(x),\qquad
Q(h)\ge cn^4D^{-12}Q(w_D).
\tag{GC16}
\]

For the same actual source, translation invariance and Minkowski give

\[
\sqrt{V(h)}
\le\frac n{W_{2D}}\sqrt{V_{2D}}
\le CnD^{-3}\sqrt{V_D}.
\tag{GC17}
\]

Both powers of the actual variance denominator are retained. Hence

\[
\boxed{B(P_{2D}*g)\ge c_*B_D,}
\tag{GC18}
\]

where \(c_*>0\) is independent of \(D,n\), and the list. Source mass cancels exactly. No independence of the spin variables is used.

## 5. An unbounded relative amplification

Take \(n=\lfloor D^{7/8}\rfloor\) and the deterministic \(g_D\) selected in §3. Then

\[
\frac{B(g_D)}{B_D}
\le C\left[
\frac1{nB_D}+\frac1{DB_D}+\frac n{D^2B_D}+\frac{n^2}{D^2}
\right]\longrightarrow0
\tag{GC19}
\]

by (GC4). More explicitly, once \(D^{3/4}\log(2+D)B_D\ge1\), this ratio is at most

\[
C\big[D^{-1/8}\log(2+D)+D^{-1/4}\big].
\tag{GC20}
\]

The exact-model conclusion is therefore

\[
\boxed{
\frac{B(g_D)}{B(P_{2D}*g_D)}\longrightarrow0,\qquad
B(P_{2D}*g_D)>B(g_D)
\ \hbox{for every sufficiently large integer }D.
}
\tag{GC21}
\]

The output denominator is positive by (GC4). The input is also positive, since the expansion of \(Q(g_D)\) contains a positive diagonal term. Thus the inverse ratio tends to infinity.

Only \(DB_D\to\infty\) is needed if the number of marks may depend on the actual Binder value: take an integer \(n\asymp\sqrt{D/B_D}\). Then \(n/D\to0\), \(nB_D\to\infty\), and every term in (GC19) vanishes. This weaker native input is independently contained in native-path-capacity-anchor.md, §5.2. The stronger retained bound is used above to provide the simple power \(n=\lfloor D^{7/8}\rfloor\), without evaluating \(B_D\).

Thus the assertion

\[
B(P_R*f)\le B(f)
\quad\hbox{for every nonzero nonnegative summable }f
\hbox{ and every }R>0
\tag{GC22}
\]

fails in the prescribed critical state itself. The construction does not compare \(B_D\) with \(B_{2D}\). The microscopic positions, number of peaks, and relative source shape vary with \(D\); it does not disprove eventual monotonicity for a single fixed rescaled Schwartz profile.

## 6. Reversal at every fixed real tilt

For an actual normalized nonnegative-source spin sum, the retained scalar Lee–Yang product gives

\[
M_f(z)=\langle e^{zY_f}\rangle
=e^{g z^2/2}\prod_j(1+p_jz^2/2),\qquad
g+\sum_jp_j=1,\quad p_j\ge0,\quad B(f)=3\sum_jp_j^2.
\tag{GC23}
\]

For the bounded \(\ell^1\)-source prelimit, \(g=0\); the weaker displayed compactified form suffices. In particular \(p_j\le1\). Integration of \(s/(1+s)\) shows that

\[
\frac{t^2}{2(1+t)}\le t-\log(1+t)\le\frac{t^2}{2}
\qquad(t\ge0).
\]

Substitute \(t=p_jz^2/2\) and sum. For every real \(z\),

\[
\boxed{
\frac{z^4B(f)}{24(1+z^2/2)}
\le\frac{z^2}{2}-\log M_f(z)
\le\frac{z^4B(f)}{24}.
}
\tag{GC24}
\]

For every fixed finite \(Z>0\), all sufficiently large \(D\) consequently obey, simultaneously for \(0<|z|\le Z\),

\[
\log M_{g_D}(z)-\log M_{P_{2D}*g_D}(z)
\ge\frac{z^4}{24}
\left[\frac{c_*B_D}{1+Z^2/2}-B(g_D)\right]>0.
\tag{GC25}
\]

The Gaussian log-MGF deficit is therefore amplified by an unbounded ratio at every fixed nonzero real tilt. This is a finite-scale comparison. In fact \(B(g_D)\to0\), so (GC24) and scalar Lee–Yang compactness give a Gaussian limit for the sparse-source normalized laws. The output lower bound \(c_*B_D\) may also tend to zero. No non-Gaussian limiting witness follows.

## 7. Smooth mixture paths and the actual Palm sign

The obstruction persists for strictly positive Gaussian-mixture input. At each fixed \(D\), \(P_\epsilon*g_D\to g_D\) in \(\ell^1\) as \(\epsilon\downarrow0\), and convolution by \(P_{2D}\) is an \(\ell^1\) contraction. Since \(|\sigma_x|=1\), this source convergence gives convergence of spin sums in \(L^\infty\), and hence convergence of fourth moments, variances, and normalized MGFs. Choose \(\epsilon_D>0\) sufficiently small to preserve \(B(P_{\epsilon_D}*g_D)=o(B_D)\) and \(B(P_{2D}*P_{\epsilon_D}*g_D)\ge c_*B_D/2\). Formula (GC24) then preserves the compact-tilt ordering. The input is a finite strictly positive Gaussian mixture. No limit with \(D\) and \(\epsilon\) interchanged is required.

There is also one smooth common-width path with fixed centers for each \(D\):

\[
w_r^{(D)}(x)=\sum_{i=1}^n e^{-|x-X_i|^2/(2r^2)},\qquad
f_r^{(D)}=w_r^{(D)}/\sqrt{V(w_r^{(D)})},\qquad r>0.
\tag{GC26}
\]

Its normalized law tends to that of \(g_D\) as \(r\downarrow0\), since division by \(W_r\) does not affect normalization. At \(r=2D\) it is exactly the law of the output in (GC25). This is a Gaussian-mixture width path, not the dilation of one fixed profile about the origin.

Define

\[
q_r^{(D)}(x)=
\frac{\sum_i|x-X_i|^2r^{-2}e^{-|x-X_i|^2/(2r^2)}}
{\sum_i e^{-|x-X_i|^2/(2r^2)}},\qquad
k_r^{(D)}=\tfrac12\partial_{\log r}\log V(w_r^{(D)}),\qquad
a_r^{(D)}=q_r^{(D)}-k_r^{(D)}.
\tag{GC27}
\]

Then \(\partial_{\log r}f_r^{(D)}=a_r^{(D)}f_r^{(D)}\), and the exact variance derivative gives zero mean for \(a_r^{(D)}(u)\) under \(f_r^{(D)}(u)f_r^{(D)}(v)G(u-v)\). The finite occurrence switch in batch 15, BS12–BS14, therefore gives

\[
\partial_{\log r}\log M_{f_r^{(D)}}(z)
=-z^2\operatorname{Cov}_{\Pi_{f_r^{(D)},z}}
\left(a_r^{(D)}(u),1-\frac1{K_u}\right).
\tag{GC28}
\]

The probability on the right is exactly the pair-source probability and independent complete even Taylor spectator law from RP3–RP4, for \(f=f_r^{(D)}\), followed by the original two currents. It keeps all ordered occurrences, repeats, and the actual integer total; \(K_u\) counts the other occurrences in the original root component. It is an unwired identity. No extra vacuum or source-dependent replacement probability is inserted.

For a direct check of the normalization, differentiation gives \(z\sum_u a_r(u)f_r(u)m_u(z)\). At a fixed root, summing the complete odd-source switching identity identifies
\[
z^2f_r(u)(Gf_r)(u)-zf_r(u)m_u(z)
=z^2\Pi_{f_r,z}\!\left[\left(1-K_u^{-1}\right)\mathbf1_{\{U=u\}}\right].
\]
Multiply by \(a_r(u)\) and sum. The first term vanishes by exact centering, proving (GC28). Fixed source truncations and free exhaustion precede the complete Gaussian source and Taylor sums, exactly as in the read RP/BS proof. At fixed \(D,r,z\), Gaussian quadratic majorants justify the unbounded score. No uniform current theorem for a growing source cardinality is used.

For each fixed nonzero real \(z\), (GC25), continuity at \(r=0\), and smoothness for \(r>0\) force the derivative in (GC28) to be negative somewhere in \((0,2D)\). Thus the actual source-position covariance is positive on these native Gaussian-mixture paths. The outer convolution scale \(2D\) is arbitrarily large; no lower bound on the intermediate \(r\) is claimed. There is no conclusion about the sign of the original single-Gaussian covariance in RP20.

## 8. Research consequence and verification

The prior exact-model diagnostic ruled out pointwise ordering in endpoint spread and conditional stochastic ordering of endpoint radius, while leaving full Gaussian averaging undecided. The present result rules out a different possible repair: native translation invariance and genuine Gaussian convolution still do not imply normalized monotonicity uniformly over positive source shapes. The counterexample preserves the microscopic model.

The mechanism is quantitative. A sparse source cloud retains diagonal variance of order \(n\), while its normalized fourth deficit is \(o(B_D)\). Gaussian convolution distributes each marked source across the source-scale region. Its raw variance and fourth form then carry matching powers of \(n\), leaving at least a constant multiple of the original Gaussian fourth deficit in their ratio. Raw positive-cone comparisons cannot be divided by the separately changing variance without controlling that imbalance.

The original single-Gaussian signed primitive remains open. A useful monotonicity or cancellation theorem for it must retain more than positivity, stationarity, and an arbitrary Gaussian convolution. In particular this result does not license a claim that every possible spatial monotonicity method fails.

No mathematical executable, Ising simulation, finite-graph enumeration, sampled source list, or numerical critical estimate was used. Equation (GC11) is an exact analytical finite-sample identity used by the probabilistic method. The branch wrote only this new scratch proof and its source ledger. An independent reconstruction of the collision coefficients, uniform output bound, and scope of (GC28) is requested before publication.

