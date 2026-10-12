# Exponential tails of the raw current certificate and the cost of selection

Ising 3.3.3. MCE-v1 author manuscript, 2026-10-12 UTC. Current proof author: /root. This is subsequent research after root's complete reading of the frozen MPC-v1 author candidate; MPC's complete independent review was still pending when the initial draft was formed. Its later actual disposition is recorded in Section 8. No MCE adoption or independent verdict is entered here. All earlier manuscripts remain unchanged. The original fixed-power, all-positive-real-mesh, unique non-Gaussian conformal-limit problem remains **OPEN**.

The question here is how much the original completion density would have to grow before the raw-current square certificate could cease to be negligible. MPC supplies its first-moment decay and an L4 interpolation bound. The conditional current-to-spin inequality actually supplies every higher moment. Combining those moments gives a uniform exponential tail, a logarithmic improvement of the square-moment estimate, and an extension from bounded densities to original-law Lq densities. These are bounds on that certificate alone; no upper bound on the selected physical spin moment or its actual Gaussian prediction follows.

## 1. Original objects and the precise required interfaces

Keep the original critical free zero-field nearest-neighbor state on Z3. At every real R at least one use its actual Gaussian source, its original variance and both ordered priors:

\[
w_z=e^{-|z|^2/(2R^2)},\quad W=\sum_z w_z,\quad
M=\sum_z w_z\sigma_z,\quad V=E_\mu M^2,\quad
\pi(a,b)=w_aw_bG_{ab}/V.
\tag{MCE1}
\]

The generating pair has law pi, the first current has boundary a symmetric-difference b, the second is an independent vacuum current, and the target pair independently has the same original prior. Let P be that full marked law, including the actual original ordinary completion if a record is used. Let N be the complete total integer current, with positive-support components K, including isolated vertices. Write

\[
C_N=\sum_K W_K^2,\quad W_K=\sum_{z\in K}w_z,\quad
X_N=C_N/V\ge0,\quad d_R=E_P X_N.
\tag{MCE2}
\]

Physical spins are appended by the original complete-current kernel K_G(N): fair q colors on complete N components, original same-color augmentation coins on G, and fair first-spin signs on the resulting complete augmented components. All exposed positive counts remain in N. Define U=M_w^1 M_w^2/V. This kernel is the existing CFK/NFK/SSG construction, with its complete-component critical passage; no new current coupling or residual fresh law is defined here.

The exact inputs required from the existing sources are

\[
X_N^2\le E[U^2\mid\hbox{all pre-color data}],\qquad
dP_{\rm nat,spin}=h_w\,d\eta,\quad
\eta=\mu\otimes\mu,\quad \|h_w\|_{L^2(\eta)}\le\sqrt3,
\tag{MCE3}
\]

and the nonnegative-source Gaussian moment ceiling

\[
E_\mu M^{2n}\le(2n-1)!!\,V^n\quad(n\ge1).
\tag{MCE4}
\]

CMS supplies the conditional square inequality; MPC11 with equal sources is another proof of that same input. The actual h_w identity and its L2 ceiling belong to SSG/CFK/NFK. MCE4 is the standard nonnegative-source Lee-Yang/Wick bound, used in those sources. Its coefficient argument is also immediate from the QAC scalar product representation: for the variance-one scalar Z, its moment generating function is exp(bz2) times the product of (1+gamma_j z2), where b+sum gamma_j=1/2 and all coefficients are nonnegative. Each factor is bounded coefficient by coefficient by exp(gamma_j z2). Finite products followed by their monotone coefficient limits therefore give MCE4 at every order. This invokes no higher-Ursell monotonicity conjecture.

For the quantitative application only, the new MPC fixed-source switching and original-prior summation give

\[
0\le d_R\le {\mathcal B_G(w)\over V}+{2\lambda_R^2\over V}
\le C R^{-1/3},\qquad
\mathcal B_G(w)=\sum_{x,y}w_xw_yG_{xy}^2.
\tag{MCE5}
\]

That last rate uses SG's weak all-integer susceptibility bound, MMS/IR and the original discrete Gaussian envelope, not a strict susceptibility refinement or an assumed exponent. MCE5 is a separately identified MPC result pending its complete review at this draft's formation. Sections 2–4 below only require MCE3–4 and the number d_R; their analytic inequalities do not assume MCE5 or Binder collapse.

## 2. Every integer moment and a uniform exponential tail

For each integer n at least two, the function t to t^(n/2) is convex on the nonnegative half-line. Applying it to MCE3, then conditional Jensen under that same physical kernel, gives

\[
X_N^n\le\big(E[U^2\mid\hbox{pre-color data}]\big)^{n/2}
\le E[|U|^n\mid\hbox{pre-color data}].
\tag{MCE6}
\]

Integrate the original P. Cauchy under the genuine independent-spin reference eta, followed by MCE4, gives

\[
E_P X_N^n\le E_\eta[h_w|U|^n]
\le\sqrt3\,(E_\eta|U|^{2n})^{1/2}
=\sqrt3\,{E_\mu M^{2n}\over V^n}
\le\sqrt3\,(2n-1)!!.
\tag{MCE7}
\]

Reference independence is used only under eta in the equality. Neither independence of the actual selected replicas nor equality in the conditional lower certificate is asserted. This proof works for odd n as well: the Jensen exponent n/2 need not be integral. In particular d_R is at most (3 sqrt3)^(1/2), and hence at most 3.

For 0 at most t less than 1/2, monotone convergence of the nonnegative power series and the Gaussian-square series give

\[
E_P e^{tX_N}
\le1+t d_R+\sqrt3\big[(1-2t)^{-1/2}-1-t\big].
\tag{MCE8}
\]

There is no interchange relying on a prior exponential integrability assertion. The partial power series increase; their expectations have the displayed finite upper bound, which establishes that integrability. A simpler universal bound adequate below is

\[
E_P e^{X_N/4}\le3,\qquad
P(X_N>x)\le3e^{-x/4}\quad(x\ge0).
\tag{MCE9}
\]

Indeed (2n-1)!! is at most 2^n n!, so the terms n at least two at t=1/4 sum to at most sqrt3/2. The constant and linear terms total at most 1+3/4, making their sum less than 3. The probability estimate is Markov's inequality on this actual marked-current law. No tail statement for U or a completed attachment density is being substituted.

## 3. First moment to any fixed higher moment, with a logarithm

Suppose first that 0<d:=d_R<=1, and put L=log(e/d)>=1. For any fixed real p>=2 choose T=4pL. Splitting at T, the small part is bounded by T^(p-1)d. On the large part, x^p exp(-x/4) is nonincreasing for x>=T, since its logarithmic derivative is p/x-1/4<=0. Therefore MCE9 yields

\[
E_P[X_N^p\mathbf1_{\{X_N>T\}}]
\le T^p e^{-T/4} E_P e^{X_N/4}
\le3(4p)^p L^p(d/e)^p.
\tag{MCE10}
\]

For 0<d<=1, d log(e/d)<=1; this follows by differentiating d(1-log d), which is increasing up to its value one at d=1. Since p>=2, d^(p-1)L<=dL<=1. The two parts consequently give the completely explicit estimate

\[
\boxed{\quad
E_P X_N^p\le A_p\,d_R\,[\log(e/d_R)]^{p-1},\qquad
A_p=(4p)^{p-1}+3(4p)^p e^{-p}.
\quad}
\tag{MCE11}
\]

If d_R=0, nonnegativity gives X_N=0 almost surely and all the estimates are read as zero, without a logarithm. If d_R>1, retain MCE7 for integer moments and MCE9 for arbitrary real moments; MCE11 is only used on its stated range. On any family where d_R tends to zero, every fixed finite positive moment tends to zero: p>=2 follows from MCE11, and lower powers follow from conditional or ordinary Holder interpolation. This is stronger than L1 convergence alone because its proof retained the uniform exponential tail.

The square case, with \(A_2=8+192/e^2\), is

\[
E_P X_N^2\le A_2 d_R\log(e/d_R).
\tag{MCE12}
\]

The square-root/fourth-moment method used in MPC33 remains valid. MCE12 is a subsequent strengthening using all moments; the original frozen MPC estimate is not altered.

## 4. Actual bounded and Lq completion densities

Let j_R be a nonnegative density selected before physical coloring, augmentation and Gaussian noise. It may depend on the full marked currents and original completion. Let the actual pool rule choose pre-color coefficients 0<=v_beta<=w, with its required observation measurability as in MPC. Its raw mixed certificate satisfies, pathwise before coloring,

\[
g_R={1\over V^2}E_P\left[j_R\left(\sum_K W_K v_\beta(K)\right)^2\right]
\le E_P[j_R X_N^2].
\tag{MCE13}
\]

The same right side bounds the CW sum-of-fourth-powers certificate. No conditional residual-current law is required for this domination, so record measurability is not silently added to the density hypothesis. The measure P and both original priors remain unchanged.

For 0<=j_R<=B_R, MCE12 gives

\[
g_R\le A_2 B_R d_R\log(e/d_R)\qquad(0<d_R<=1).
\tag{MCE14}
\]

More generally, fix 1<q<infinity and q'=q/(q-1). If the actual original-law norm J_R=||j_R||_(Lq(P)) is finite, Holder and MCE11 with p=2q' give

\[
\boxed{\quad
g_R\le A_{2q'}^{1/q'}J_R d_R^{1/q'}
[\log(e/d_R)]^{2-1/q'}.
\quad}
\tag{MCE15}
\]

The exponent on the logarithm is 1+1/q. The norm is measured under the original probability P, not a proper-Q continuation or a spin law with a different source bias. No finiteness of this norm for an unrestricted original xi-sector is supplied by this theorem. In particular a bounded first moment of j alone does not authorize the q>1 conclusion. The case q=infinity is precisely MCE14 with q'=1 and J_R=B_R.

These estimates concern unnormalized selected integrals. A normalized selected certificate is g_R/m_R, where m_R=E_P j_R; division requires a positive mass and needs its actual lower bound for a uniform limit. A zero mass gives a zero integral. A positive lower bound on the normalization is not silently inferred from a density norm.

## 5. All-real critical rates and a necessary density cost

After the separately reviewed MPC first-moment result MCE5 is available, its all-real rate inserted into MCE14 gives

\[
g_R\le C B_R R^{-1/3}\log R
\quad\hbox{for every sufficiently large real }R.
\tag{MCE16}
\]

This substitution is valid even if d_R is much smaller than R^(-1/3): the function d log(e/d) is increasing on (0,1]. One must not simply upper-bound log(e/d_R) by log R in isolation. Therefore B_R=o(R^(1/3)/log R) suffices for g_R to vanish, including fixed bounded sectors.

For fixed 1<q<infinity the analogous consequence is

\[
g_R\le C_q J_R
R^{-1/(3q')} (\log R)^{2-1/q'}.
\tag{MCE17}
\]

For a rigorous substitution, write a=1/q' and b=2-1/q'. The derivative with respect to d of d^a[log(e/d)]^b has the sign of a-b/log(e/d), which is positive for all sufficiently small d. This proves the claimed eventual monotonicity and hence MCE17 from the upper bound on d_R. In particular J_R=o(R^(1/(3q'))/(log R)^(2-1/q')) suffices. Constants depend on the fixed q and critical model, not on the particular real radius, record or pool rule. No extra relation between Binder deficit and Gaussian strength is used.

Conversely, if this very certificate were to have g_R>=g_0>0 while j_R<=B_R, MCE16 necessarily requires

\[
B_R\ge c g_0\,{R^{1/3}\over\log R}
\quad\hbox{eventually along that family}.
\tag{MCE18}
\]

This is a necessary cost only. It neither constructs such a completion density nor makes the same-pool response stay positive: the actual prediction inequalities also retain B_R, m_R, the original strength and their denominators. Increasing a formal density allowance cannot by itself repair the original physical argument.

## 6. Conditional physical variance and mixed costs

The same original law also defines the nonnegative conditional physical variance

\[
A_N=E[(M_w^1)^2\mid\hbox{pre-color data}],\qquad
Y_N=A_N/V\ge0.
\tag{MCE19}
\]

The original current-to-spin construction gives the same A_N as the conditional expectation of the sum of squared Gaussian masses of augmented components. No augmented component or latent color is thereby made observable. The following bounds use only the conditional expectation definition, MCE3's genuine marginal and MCE4; they do not require any new finite-component decomposition.

For every integer n at least one, conditional Jensen and Cauchy give

\[
E_PY_N^n
\le E_{\rm nat}[(M_w^1)^{2n}/V^n]
\le\sqrt3\,(E_\mu M_w^{4n}/V^{2n})^{1/2}
\le\sqrt3\sqrt{(4n-1)!!}
\le\sqrt3\,4^n n!.
\tag{MCE20}
\]

For the final combinatorial bound, (4n-1)!! is at most 2^(2n)(2n)!, and binomial(2n,n) is at most 4^n; hence sqrt((2n)!) is at most 2^n n!. Under eta the unused second spin integrates to one. This does not assert a configurationwise bound on h_w or conditional independence after selecting a record.

Nonnegative power-series convergence now gives

\[
E_P e^{Y_N/8}\le1+\sqrt3<3,\qquad
Z_N=X_N+Y_N,\qquad
E_Pe^{Z_N/16}
\le\sqrt{(E_Pe^{X_N/8})(E_Pe^{Y_N/8})}\le3.
\tag{MCE21}
\]

The last inequality is Cauchy on the original common probability P, not independence of X_N and Y_N. MCE9 controls its first factor because X_N is nonnegative. The sum has a uniform exponential moment even though its first moment need not vanish.

For any fixed real r at least one and 0<d_R<=1 put L=log(e/d_R) and T=32rL. On Z_N<=T,
(X_NY_N)^r=X_N X_N^(r-1)Y_N^r is at most X_N T^(2r-1). On the complementary event, X_NY_N<=Z_N^2/4 and z^(2r)exp(-z/16) is nonincreasing for z>=T>=32r. MCE21 therefore gives

\[
E_P[(X_NY_N)^r\mathbf1_{\{Z_N>T\}}]
\le3\,4^{-r}T^{2r}e^{-T/16}
=3\,4^{-r}(32r)^{2r}L^{2r}(d_R/e)^{2r}.
\tag{MCE22}
\]

Since d_R^(2r-1)L<=d_R L<=1, adding the small part proves

\[
\boxed{\quad E_P(X_NY_N)^r
\le D_r d_R[\log(e/d_R)]^{2r-1},\qquad
D_r=(32r)^{2r-1}+3\,4^{-r}(32r)^{2r}e^{-2r}.\quad}
\tag{MCE23}
\]

If d_R=0, X_N=0 almost surely, so the mixed quantity is zero as well. If d_R>1, the exponential moment in MCE21 still bounds every fixed mixed moment, without invoking the logarithmic formula. No small first moment of Y_N is assumed.

Consequently, for 0<d_R<=1, a nonnegative pre-color density j_R has the additional costs

\[
\begin{aligned}
E_P[j_RX_NY_N]&\le D_1 B_R d_R\log(e/d_R)
&& (0\le j_R\le B_R),\\
E_P[j_RX_NY_N]&\le D_{q'}^{1/q'}J_R d_R^{1/q'}
[\log(e/d_R)]^{2-1/q'}
&& (1<q<\infty).
\end{aligned}
\tag{MCE24}
\]

These are direct applications of MCE23 with r=1 or r=q' and Holder. The original probability, norm and unnormalized-mass conventions are the same as in Section 4. MCE5 yields the same sufficient growth ranges in MCE16–17 for this mixed cost, with different constants. These bounds are useful when a separate correctly proved finite remainder is dominated by C_N A_N; such a domination is an additional theorem, not supplied or presumed by MCE19–24. In particular MCE24 does not bound the entire conditional physical four-moment by that remainder.

## 7. Stability under conditional averages

Let H and J be any two sub-sigma-fields of the original pre-color probability space. They need not coincide or be nested. Define their ordinary original-law conditional averages

\[
\bar X=E_P[X_N\mid H],\qquad
\bar Y=E_P[Y_N\mid J].
\tag{MCE25}
\]

Conditional Jensen retains the relevant exponential bounds and the first moment:

\[
E_P\bar X=d_R,\quad E_Pe^{\bar X/4}\le3,\quad
E_Pe^{\bar Y/8}\le3,\quad
E_Pe^{(\bar X+\bar Y)/16}\le3.
\tag{MCE26}
\]

The last assertion follows by Cauchy exactly as in MCE21. No independence of the two conditional averages, and no conditional equality of laws after a selection, is required. Taking J to be the full pre-color sigma-field also allows Y_N itself in place of its average.

The threshold argument in MCE22–23 used only nonnegativity, the first moment of its first factor, and the exponential bound for their sum. It therefore applies verbatim to these two averages, with the same explicit constant D_r:

\[
E_P(\bar X\bar Y)^r
\le D_r d_R[\log(e/d_R)]^{2r-1}
\quad(r\ge1,\ 0<d_R\le1).
\tag{MCE27}
\]

MCE24 and its bounded or Lq density consequences follow unchanged for this product. The density need not be H- or J-measurable: Holder is applied on the original common probability P, without moving it through a conditional expectation. If a separate theorem gives a nonnegative quantity Z_R<=a_R bar X for a deterministic a_R>=0, then the same right sides multiplied by a_R bound E_P[j_R Z_R bar Y]. This last application requires the actual pointwise domination; no such geometric or padding statement is assumed here. The d_R=0 case is again zero by nonnegativity. Thus these analytic estimates can be used after genuinely justified information projections without resampling any original auxiliary randomness.

## 8. Limits, roles and remaining question

The new proofs operate on the already constructed actual infinite current/physical-spin probability at each fixed real R. They use conditional Jensen, the true h_w marginal, all-order nonnegative-source moment bounds and monotone convergence of nonnegative series. They do not pass a nonlocal connection through cylinder convergence or assert a new uniform component-volume limit. MPC's separate complete-component switching passage is needed for MCE5 and remains explicitly a dependency.

MCE does not add a new query, reveal a latent current component, or modify the natural K_G observation protocol. Its moment and norm estimates can be used with a record already chosen before colors; the resulting sufficient smallness is about the raw certificate in MCE13. CMS's lower bound places the actual U2 above that certificate, so every vanishing claim here is consistent with a positive selected U2. Augmentation contributions and genuinely accessible same-pool physical information remain separate unresolved quantities.

The current author actually read the complete frozen MPC-v1 main 390 LF, contribution record 55 LF and ten-group request 27 LF before this derivation, after earlier complete personal readings of the relevant SSG/CMS/QAC bodies and reviews. That source intake is not an MPC review vote. After the original MCE1–18 draft had been written, selected-spin reported its independent finite C_N A_N estimates and later froze them as FCC-v1. This motivated the mixed-cost interface in Section 6; root supplied the new all-order Y_N estimate, exponential control of X_N+Y_N and every-moment mixed-tail proof here. No FCC finite bound is assumed as a premise in MCE19–24, and no FCC formula or proof is credited to root. FCC remains a separate candidate with its own author and review obligation. The prospective MCE reviewer has not received these formulas or this draft at formation. No mathematical software, simulation or received helper was used; all deductions above are analytic. Publication requires a separate complete nonauthor review of this whole MCE manuscript.

After formation, the actual complete MPC review was delivered with PASS within its stated scope, zero mandatory corrections, zero unresolved blockers and zero candidate repairs. Root personally read its entire 298-LF main, 364-LF formula/request coverage, 908-LF source coverage, 100-LF source scope, 60-LF execution record and its acquisition/integrity/readback records. Root also read the actual 15-LF author acceptance and 23-LF source-locator clarification. This supplies the separately identified source disposition needed for MCE5; the earlier formation-time pending statements above remain historical statements. The exact MPC review, its source-scope records and the subsequent acceptance are bound separately in this candidate's final source package. Adopting that source does not transfer its review vote to MCE.
