# Dilute bulk spin observations: full posterior transfer on a Gaussian branch

Research date: 2026-10-04. Starting remote main: `b215e1914a2d429739dac8ee213d97b37c4ce7b1`. Original obligation: O3. The predecessor remains read-only. This batch changes from deterministic magnetic perturbations to the complete record of independently sampled, actually observed spins. It proves an information-transfer implication under explicit covariance and small-defect hypotheses; it does not prove those hypotheses on a new critical sequence or a positive limiting fourth defect.

The distinction from a fixed list of noisy averages is essential. The conditional expectation below uses the entire random mask and every spin observed in that mask. An all-degree likelihood estimate, followed by control of its denominator, is what permits the information limit. No fixed-degree approximation is asserted to be sufficient without that estimate.

## 1. Setting and the precise conclusion

Work with the critical infinite-volume free nearest-neighbour Ising state on Z^3. Every observation and source at a fixed N has finite support; all finite identities can first be proved in free outer boxes and passed to this state. Write

\[
 G(i,j)=E\sigma_i\sigma_j,\quad
 \chi_N=\sum_{|j|_\infty\le N}G(0,j),\quad
 X_N(f)=\frac{\sum_i f(i/N)\sigma_i}{\sqrt{N^3\chi_N}}.
 \tag{1}
\]

The theorem also holds for triangular arrays of finite zero-field ferromagnetic Ising models with the same stated hypotheses. It makes no claim that a finite free box of side N is the marginal of the infinite state.

Fix a bounded bulk cube D of positive volume and a nonzero nonnegative smooth compact source f. Choose a smooth compact nonnegative envelope phi that is at least one on a neighbourhood of the closure of D and the support of f. Choose a larger bounded cube E containing the support of phi. Use lattice cells Q_i=i/N+[0,1/N)^3, with f_N and phi_N equal to f(i/N) and phi(i/N) on Q_i. Let D_N={i:Q_i is contained in D}, and extend observation step operators by zero on the remaining boundary layer of D. Strong L2 convergence and uniform integrability make this O(1/N)-thick layer harmless. The cube E has a positive margin around the support of phi. On E x E define the step kernel

\[
 C_N(x,y)=\frac{N^3}{\chi_N}G(i,j),\qquad x\in Q_i,\ y\in Q_j.
 \tag{2}
\]

Along the sequence under consideration assume:

* `chi_N -> infinity` and `chi_N/N^3 -> 0`.
* C_N converges strongly in L2(E x E) to a nonnegative symmetric kernel C. Its integral operator is positive, as follows also from finite covariance positivity. This includes the diagonal cell blocks; they are not discarded before taking the limit.
* The envelope fourth defect tends to zero: `d_N(phi)=3(E X_N(phi)^2)^2-E X_N(phi)^4 -> 0`.

These are hypotheses, not conclusions for all critical scales. They explicitly exclude a contact covariance in the observation region. Section 3 proves that they imply the needed all-order Gaussian moment kernels on D and on the source support, without assuming pointwise higher correlation convergence.

Let K be the restriction of the C operator to L2(D), and put

\[
 u(x)=\int C(x,y)f(y)\,dy\quad(x\in D),\qquad
 v=\iint f(x)C(x,y)f(y)\,dx\,dy>0.
 \tag{3}
\]

Choose p_N in (0,1) with

\[
 \alpha_N=p_N\chi_N\longrightarrow\alpha>0,
 \qquad \alpha\|K\|<1.
 \tag{4}
\]

Observe a Bernoulli-p_N subset of D_N, independently of the spins. The complete transcript is

\[
 \mathcal T_N=(B_i,B_i\sigma_i:i\in D_N),
 \quad B_i\overset{\rm iid}{\sim}{\rm Bernoulli}(p_N).
\]

Define cell averages h_{N,i} of h in L2(D), extending h by zero when necessary, and the observable linear statistic

\[
 Z_N(h)=\frac1{\sqrt{p_NN^3}}\sum_{i\in D_N}B_i\sigma_i h_{N,i},
 \quad k=(I+\alpha K)^{-1}u,
 \quad Q_\alpha=\alpha\langle u,k\rangle,
 \quad v_\alpha=v-Q_\alpha.
 \tag{5}
\]

**Full-transcript prediction theorem.** Under (1)--(4), with expectations over both spins and the independent mask,

\[
 \boxed{E\left|E[X_N(f)\mid\mathcal T_N]-\sqrt{\alpha_N}Z_N(k)\right|^2\to0,}
 \tag{6}
\]

\[
 \boxed{E\left|\operatorname{Var}(X_N(f)\mid\mathcal T_N)-v_\alpha\right|\to0,\qquad
 E\{E[X_N(f)\mid\mathcal T_N]^2\}\to Q_\alpha.}
 \tag{7}
\]

The same statement has a purely finite-covariance implementation. With z_i=B_i sigma_i, c_(N,i)=E[X_N(f) sigma_i], and G_(D,N)=(G(i,j)) on D_N, define

\[
 \ell_N(z)=c_N^{\mathsf T}\bigl[(1-p_N)I+p_NG_{D,N}\bigr]^{-1}z.
 \tag{6a}
\]

This is the exact best unconditional linear predictor from the sampled spins, with coefficient zero at unobserved sites through z. Then E|m_N-ell_N|^2 tends to zero too. The inverse is well-defined since p_N<1. It uses only original finite covariance entries, not the unknown continuum operator. For a realized mask, the best linear predictor may use mask-dependent coefficients; it lies between ell_N and the full posterior in squared error, so its excess improvement likewise tends to zero after averaging over masks.

In particular all nonlinear predictors measurable with respect to the whole microscopic transcript have asymptotically no explained-variance advantage over the displayed linear predictor. This is stronger than a lower bound from one or finitely many observed averages. The expectations use an independent mask and the actual spin law. The corresponding errors also vanish for typical masks as stated below; this is not a theorem about an adaptively selected mask or every deterministic mask.

There is also a posterior distribution statement. If Pi_N is the conditional scalar law of X_N(f) given the transcript and m_N is its conditional mean, then

\[
 E\,d_{\rm BL}\bigl(\Pi_N,\mathcal N(m_N,v_\alpha)\bigr)\longrightarrow0.
 \tag{8}
\]

Here d_BL tests real functions with both sup norm and Lipschitz constant at most one. Section 6 supplies the moment/tightness justification. No total-variation equivalence of growing discrete experiments with a continuum experiment is claimed.

These conclusions include a typical-mask version. If P_N(B)=E_sigma[m_N^2|B] is the full explained variance for a fixed realized mask, then

\[
 E_B|P_N(B)-Q_\alpha|\to0.                                 \tag{8a}
\]

Indeed, independence of the mask gives `P_N(B)=v_N-E_sigma[Var(X_N(f)|T_N)|B]`; apply (7). Likewise the conditional-on-mask versions of the nonnegative errors in (6) and (8) tend to zero in L1 over masks, hence in probability. This requires no claim of a uniform deterministic-mask bound.

## 2. The exact likelihood contains all observed spins

Introduce a reference law R_N with the same Bernoulli mask, and independent fair signs eta_i at observed sites. Write z_i=B_i eta_i. Under R_N the z_i are independent, take values 0,+1,-1, and have variance p_N. Define

\[
 L_N(z)=E_\sigma\prod_{i\in D_N}(1+z_i\sigma_i),\qquad
 A_{r,N}(z)=E_\sigma\left[X_N(f)^r\prod_{i\in D_N}(1+z_i\sigma_i)\right],\quad r\ge0.
 \tag{9}
\]

A_0=L. For the actually sampled mask S, the product is 2^{|S|} times the indicator of the observed spin pattern. Thus the physical transcript law P_N is exactly L_N dR_N, and A_r/L is exactly its conditional r-th source moment. All patterns have positive finite-support probability at finite nearest-neighbour coupling, so L_N>0. In particular `E_R L_N=1` for EACH fixed mask, not just after averaging it.

If sigma_A denotes the product over the distinct indices of A, then

\[
 A_{r,N}=\sum_{A\subseteq D_N}E[X_N(f)^r\sigma_A]\prod_{i\in A}z_i,
\]
\[
 \boxed{E_R[A_{r,N}A_{s,N}]
 =\sum_{A\subseteq D_N}p_N^{|A|}
 E[X_N(f)^r\sigma_A]E[X_N(f)^s\sigma_A].}
 \tag{10}
\]

This is elementary orthogonality under the reference law. It must not be used as the expectation of a posterior statistic under the physical law without multiplying by L_N. In particular the explained variance is

\[
 E_{P_N}m_N^2=E_R\frac{A_{1,N}^2}{L_N},
 \qquad \frac{A_{1,N}^2}{L_N}\le A_{2,N}.
 \tag{11}
\]

The inequality is ordinary Cauchy--Schwarz in the positive pinned-spin weight in (9). Its role is to control the inverse likelihood without any asserted lower bound uniform over transcripts.

## 3. From a small envelope defect to L2 moment kernels

The finite zero-field Ising pairing bound gives, including repeated labels,

\[
 0\le S_{2m,N}\le W_{2m}[C_N],\qquad S_{2m+1,N}=0,
\]

where `S_{j,N}=(N^3/chi_N)^(j/2) E sigma_(i_1)...sigma_(i_j)` on cell products, and W is the Gaussian Wick sum. The standard fourth-defect comparison additionally bounds a fixed-order Wick deficit, contracted with a positive test, by a constant times its fourth defect and a power of its variance. The exact finite input is Aizenman, arXiv:2112.04248v3, Proposition 7.2, equation (7.1); no d>=4 scaling theorem from that paper is used.

Consequently, on a bounded region E_0 containing D and the source support with phi>=1,

\[
 \|W_{2m}[C_N]-S_{2m,N}\|_{L^1(E_0^{2m})}\to0.
 \tag{12}
\]

Indeed contracting the nonnegative deficit with phi dominates this integral. The contracted comparison is at most
`(3/2) binom(2m,4) (2m-5)!! d_N(phi) (E X_N(phi)^2)^(m-2)` for m>=2; the variance is bounded by the kernel hypothesis. For m=1 there is no deficit.

There is an important upgrade here. Strong L2 convergence of C_N implies strong L2 convergence of every Wick sum on E^{2m}: for each fixed pairing its factors use disjoint variable pairs, so tensor-product norms factor, and a telescoping product proves convergence. Their squared magnitudes are therefore uniformly integrable. The deficit in (12) tends to zero in measure and is bounded by W_{2m}[C_N]; its square is uniformly integrable. Hence

\[
 \boxed{S_{j,N}\longrightarrow W_j[C]\quad\hbox{strongly in }L^2(E_0^j)
        \quad\hbox{for every fixed }j.}                    \tag{13}
\]

Here W_j=0 for odd j. This uses a strong L2 hypothesis on the TWO-point kernel, not an unjustified strong convergence consequence of weak field laws alone.

The marked kernels

\[
 H_{r,j,N}(x_1,\ldots,x_j)
 =(N^3/\chi_N)^{j/2}E[X_N(f)^r\sigma_{i_1}\cdots\sigma_{i_j}]
 \tag{14}
\]

are integrals of S_{r+j,N} against r copies of the cell version of f. Cauchy--Schwarz and (13) give strong L2 convergence on D^j to
`H_(r,j)=E[X^r Phi(x_1)...Phi(x_j)]`, where (X,Phi) is the centered Gaussian family with covariance C and X=Phi(f). The source need not be in D.

Remove only the cell products in which two OBSERVATION indices coincide. Their measure tends to zero, and (13) plus uniform integrability shows that their L2 contribution tends to zero. Source-observation coincidences were already included in the integration and need no artificial removal. This verifies the square-free coefficients needed in (10).

## 4. An all-degree determinant bound, with marked sources

This is the step that prevents a finite-degree approximation from concealing extra microscopic information. It is a finite all-graph statement, independent of a scaling limit.

Let G_D be the spin covariance matrix on the observed sites, let X be a nonnegative linear source of variance v, and take any t>=0 with t||G_D||<1. Wick domination in both independent replicas gives

\[
 \sum_{A\subseteq D}t^{|A|}(E[X^r\sigma_A])^2
 \le E_{\rm Gauss}\left[Z^r Z'^r\exp\left(t\sum_{i\in D}\xi_i\xi_i'\right)\right].
 \tag{15}
\]

The two Gaussian replicas (Z,xi),(Z',xi') have the same source/observation covariance as their Ising counterparts and are independent before the tilt. To see the direction without a pointwise comparison of signed products, expand the Gaussian exponential. The terms using distinct sites reproduce the Wick upper bounds for the left side. All extra terms have nonnegative expectations, since all joint covariances are nonnegative. Absolute Gaussian integrability follows from t||G_D||<1, including the fixed polynomial insertion, so this coefficient comparison is legitimate.

The normalizing Gaussian integral is

\[
 \mathcal D(t)=\det(I-t^2G_D^2)^{-1/2}.
\]

In the tilted Gaussian probability law the variance of either marked source is at most `v/(1-t^2||G_D||^2)`. For example, with c_i=E[X sigma_i], its exact value is
`v+t^2 c^T G_D(I-t^2G_D^2)^(-1)c`.
The joint covariance block implies c^T G_D^(-1)c<=v; diagonalization proves the bound. Finite Ising G_D is positive definite, and a singular Gaussian comparison is handled by its supported subspace. Cauchy--Schwarz for the two marked powers now gives

\[
 \boxed{\sum_A t^{|A|}(E[X^r\sigma_A])^2
 \le\mathcal D(t)(2r-1)!!
       \left(\frac{v}{1-t^2\|G_D\|^2}\right)^r.}           \tag{16}
\]

For r=0 the last factors mean one. Also

\[
 \log\mathcal D(t)\le
 \frac{t^2\operatorname{Tr}(G_D^2)}{2(1-t^2\|G_D\|^2)}.
 \tag{17}
\]

Under the cell isometry, K_N on D has the same nonzero eigenvalues as G_D/chi_N. By strong Hilbert--Schmidt convergence, `||K_N|| -> ||K||` and `||K_N||_HS` is bounded. Choose any theta>1 with theta alpha ||K||<1, then take t=theta p_N in (16). Equations (16)--(17) are uniform in large N for each fixed r. Orthogonality in (10) therefore yields

\[
 \boxed{\|A_{r,N}-A_{r,N}^{(\le m)}\|_{L^2(R_N)}^2
       \le C_{r,\theta}\theta^{-m}.}                      \tag{18}
\]

Thus ALL degrees, not just any fixed finite list, are uniformly controlled. The same estimate bounds A_2 in L2 and will make (11) uniformly integrable.

## 5. Convergence of the likelihood and marked likelihoods

Put xi_(N,i)=z_i/sqrt(p_N) under R_N, and define reference white-noise statistics
`W_N(h)=N^(-3/2) sum_i h_(N,i) xi_(N,i)`.
Their variances are cell L2 norms. Since p_N N^3 tends to infinity by (4) and chi_N/N^3->0, bounded simple-test sums satisfy the Lindeberg condition: their maximal possible summand is O((p_N N^3)^(-1/2)). Approximation in L2 proves joint white-noise convergence for arbitrary fixed L2 tests.

For a fixed degree j, (10) can be written

\[
 A_{r,N}^{(j)}=\frac{\alpha_N^{j/2}}{j!}
 \sum_{\substack{i_1,\ldots,i_j\\\text{all distinct}}}N^{-3j/2}
 H_{r,j,N}(i_1/N,\ldots,i_j/N)\prod_{a=1}^j\xi_{N,i_a}.
 \tag{19}
\]

The precise isometry is
`E_R |A_(r,N)^(j)|^2=alpha_N^j ||H_(r,j,N)^off||_2^2/j!`.
Approximate its limiting symmetric kernel by finite sums of products of indicator functions of mutually disjoint measurable cells with negligible boundaries. For those kernels (19) is a finite polynomial in independent W_N(cell) and the preceding ordinary CLT applies. Such off-diagonal simple kernels are dense in L2(D^j). The isometry, the strong kernel convergence (14), and approximation prove joint fixed-degree convergence to `alpha^(j/2) I_j(H_(r,j))/j!`, where I_j is the j-fold Wiener integral with isometry `E I_j(h)^2=j!||sym h||_2^2`.

This proof does not invoke a uniform fourth-moment assumption on xi_(N,i), which would be false: its fourth moment is 1/p_N. The elementary simple-kernel approximation handles this sparse triangular noise directly. Polynomial-chaos convergence is an established method; Caravenna--Sun--Zygouras, arXiv:1312.3357v3 / JEMS 19 (2017), supplies context, not an unverified substitution for the preceding argument.

Summing degrees with (18) proves joint convergence in distribution, under the reference laws, of every finite list of A_r,N and W_N(h) to

\[
 A_r=\sum_{j\ge0}\frac{\alpha^{j/2}}{j!}I_j(H_{r,j}).
 \tag{20}
\]

The series converge in L2 of the limiting white noise. Convergence in L2 BETWEEN different probability spaces is not being asserted. Uniform L2 tail approximation plus joint distribution convergence is the statement used next.

### The limiting likelihood is positive, even without trace class

Let (lambda_j) be the nonzero eigenvalues of K and y_j=W(e_j). With a_j=alpha lambda_j/(1+alpha lambda_j), put

\[
 \log L=\frac12\sum_j a_j(y_j^2-1)
       +\frac12\sum_j\{a_j-\log(1+\alpha\lambda_j)\}.
 \tag{21}
\]

The first series converges in L2 and almost surely because sum a_j^2<infinity; the second converges absolutely. Thus L>0 almost surely. Finite-rank likelihoods are a positive martingale with mean one, and their second moments are bounded by
`prod_j(1-alpha^2 lambda_j^2)^(-1/2)<infinity`.
They converge in L2 to exp(21), so E L=1. No determinant `det(I+alpha K)` without its compensating quadratic term is used: K need not be trace class.

This likelihood changes reference white noise into the centered Gaussian generalized observation

\[
 Y=\sqrt\alpha\,\Phi|_D+W_0,
 \quad \operatorname{Cov}(Y)=I+\alpha K,
 \tag{22}
\]

where W_0 is independent white noise. Its chaos coefficients are exactly (20) at r=0. More generally, Gaussian cylinder characteristic functions give

\[
 A_r=L\,E[X^r\mid Y=W].                                  \tag{23}
\]

One verification is to multiply (20) by exp(iW(h)) and use the Wiener-exponential identity. The result is
`exp(-||h||^2/2) E[X^r exp(i sqrt(alpha) Phi(h))]`,
which is the joint Gaussian characteristic moment of (X,Y). Cylinder functions determine these finite signed measures, proving (23). Finite-rank approximation justifies the identity without assigning point values or an L2 norm to Phi.

The Gaussian conditional mean and variance in (23) are respectively
`sqrt(alpha) W(k)` and `v_alpha=v-alpha<u,k>`.
Covariance positivity gives u_j=0 on ker K and sum_(lambda_j>0) u_j^2/lambda_j<=v. Thus Q_alpha=sum_j alpha u_j^2/(1+alpha lambda_j)<=v alpha||K||/(1+alpha||K||), proving v_alpha>=v/(1+alpha||K||)>0. Directions in ker K cause no inversion problem.

## 6. Passing the inverse likelihood and the entire posterior

The reference joint limit and L>0 permit bounded continuous functions of A_r,N/L_N to pass in distribution. To pass to the PHYSICAL transcript laws, multiply their reference expectation by L_N. The uniform L2 bound for L_N gives uniform integrability, so the tilted expectations also converge. This retains exactly the transcript likelihood; it does not replace it by fair signs.

For explained variance the integrand A_1,N^2/L_N is bounded by A_2,N by (11), and the latter has the uniform L2 bound (16). Hence the quotient is uniformly integrable under R_N. Its limit from (23) is L times the square of the Gaussian conditional mean. Therefore

\[
 E_{P_N}m_N^2\to Q_\alpha.                                \tag{24}
\]

For every fixed r the posterior moment A_r,N/L_N converges jointly under P_N to the corresponding Gaussian conditional moment. Under the physical law, conditional Jensen gives
`E_P |A_r,N/L_N|^s <= E |X_N(f)|^(rs)` for even integer choices of rs.
The original positive-source Wick bounds make all these moments uniformly bounded. In particular the posterior variance converges in distribution to the constant v_alpha and is uniformly integrable. This proves its L1 convergence in (7).

For the linear predictor in (6), one can avoid moment assumptions on the possibly unbounded L2 function k. Exact second-moment identities are

\[
 E_{P_N}[X_N(f)Z_N(h)]=\sqrt{\alpha_N}\langle u_N,h_N\rangle,
\]
\[
 E_{P_N}Z_N(h)^2=(1-p_N)\|h_N\|_2^2
                 +\alpha_N\langle h_N,K_Nh_N\rangle.       \tag{25}
\]

Here u_N=K_(E,N) f_N restricted to D. Kernel convergence gives u_N->u, v_N->v, and cell averaging gives k_N->k. Orthogonal projection yields
`E(m_N-sqrt(alpha_N)Z_N(k))^2`
`=E m_N^2-2 alpha_N<u_N,k_N>+alpha_N[(1-p_N)||k_N||^2+alpha_N<k_N,K_Nk_N>]`.
Its limit is zero by (24) and (I+alpha K)k=u. This proves (6), with no exchange of a nonlinear conditional expectation and an unproved weak limit.

To identify (6a), let u_N be as in (25) and set
`ktilde_N=[(1-p_N)I+alpha_N K_N]^(-1)u_N` in the step-function subspace. The eigenvalue bound from positivity gives a uniform inverse norm since p_N tends to zero. Hilbert--Schmidt convergence and u_N->u imply ktilde_N->k in L2. Direct substitution of the cell normalizations shows
`ell_N=sqrt(alpha_N) Z_N(ktilde_N)`.
Equation (25) bounds its L2 difference from the predictor in (6) by a constant times ||ktilde_N-k_N||_2^2, which tends to zero. Independently, E zz^T=p_N[(1-p_N)I+p_NG_(D,N)] and E X_N z=p_Nc_N give (6a) by the finite normal equations. This verifies its exact normalization and the claimed mask-dependent linear comparison.

For (8), all finite lists of posterior moments and m_N have the Gaussian-polynomial limits from (23). Centering by m_N therefore makes each fixed conditional moment converge in probability to the corresponding N(0,v_alpha) moment. The random centered posterior measures are tight in probability by their conditional second moments. To spell out determinacy: from any subsequence choose a further subsequence where all integer posterior centered moments converge almost surely, using a diagonal argument. Boundedness of a higher even moment along that subsequence controls the tail of each lower power. Any weak subsequential posterior limit consequently has every Gaussian moment and must be N(0,v_alpha). Thus the centered posterior measures converge weakly in probability. The bounded metric d_BL then converges also in expectation, proving (8). No pathwise convergence for all masks is inferred.

## 7. Actual lattice applicability and the obstruction that is NOT removed

The L2 kernel premise is available under the explicit selected-scale envelope already used in `work/overlap-operator-tangent.md`: local uniform convergence away from zero together with

\[
 0\le C_N(x,y)\le A(|x-y|+N^{-1})^{a-3},\qquad a>3/2.
 \tag{26}
\]

On every bounded set the square is dominated by a multiple of |x-y|^(2a-6), integrable in three dimensions. This proves strong L2 convergence by dominated convergence, including diagonal cell blocks. This short implication is checked here; the existence of a selected Gaussian branch satisfying the predecessor's scale assumptions is not newly established.

Likewise a verified uniform power envelope |x-y|^(-2 Delta) is square integrable in bulk when Delta<3/4. If a candidate Gaussian scaling limit satisfies that envelope, its vanishing envelope fourth defect is precisely the other premise. The theorem therefore describes the COMPLETE native dilute-spin posterior that such a Gaussian candidate would have. It does not assert that the actual Ising scaling limit is Gaussian, that all tangents satisfy (26), or that the limiting covariance is a pure power.

For fixed alpha the physical mask has expected size asymptotic to `alpha |D| N^3/chi_N`. This is a growing microscopic record, not a fixed list of probes. For u not identically zero, its limiting explained variance Q_alpha is strictly positive and its posterior variance is strictly reduced. This is fully compatible with a Gaussian candidate; observing a Gaussian variable through white noise also has positive explained variance. Consequently no O3 contradiction follows from reconstruction alone.

The old `work/coulomb-sampling-channel.md` in the predecessor concerns PLANE observations, and established fixed-probe/quenched-mask limits plus lower and upper prediction bounds. The present proof closes a full-transcript transfer for a BULK region with Hilbert--Schmidt covariance. It does not upgrade the plane result: for Coulomb C(r)=c/r, the squared restriction to a two-dimensional patch has a logarithmically divergent diagonal integral. There is no L2 likelihood bound of the present form at its fixed nonzero density parameter.

It also does not solve the replica-OVERLAP observation problem. The overlap covariance kernel is C^2; for a three-dimensional Coulomb field its Hilbert--Schmidt requirement would be integrability of C^4, which fails. The old overlap-operator note already distinguishes operator-norm convergence from this unavailable norm. Replacing spin observations by overlap observations in (15)--(18) is therefore prohibited. Nonlinear current-selected observations and very high sampling strengths alpha||K||>=1 are also outside this proof.

What is newly available is a native microscopic-to-continuum information identity in a precisely specified regime. A next useful step must either use it in an actual lattice response comparison, or control the excluded ultraviolet sector for the plane/overlap channel. Repeating scalar reconstruction or improving the constant in a deterministic pin budget would not do that. O1--O5 remain unresolved as complete obligations.

## 8. Verification, provenance and scope

The accompanying checker independently builds integer finite-spin measures and complete mask/sign posterior tables. It verifies the likelihood, source-weighted likelihoods, reference orthogonality at all degrees, the likelihood-weighted posterior quotient, uniform-tail algebra, the determinant majorant including source insertions, and the finite optimal linear prediction lower bound. Exact negative controls retain the mask likelihood and distinguish a square-integrable kernel from an operator-norm limit. Finite Gaussian source insertions are checked by two separate Wick recursions and block covariance algebra. Arithmetic and any floating diagnostics are labeled separately.

The proof above supplies the analytic limits; finite tests do not prove them or establish a Gaussian critical subsequence. The Ising Wick input is attributed to its primary source. Polynomial chaos and Gaussian likelihood methods have established literature; no priority claim, independent-agent review, or proof-assistant certification is made. No Ising simulation or fitted exponent is used. The proof does not depend on the earlier tangent-rotation theorem or on CJN cumulant coupling monotonicity.
