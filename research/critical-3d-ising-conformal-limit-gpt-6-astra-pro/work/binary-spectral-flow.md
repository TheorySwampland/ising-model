# Binary posterior dissipation and a complete even gap for latent-sign blocks

Research date: 2026-10-03. Baseline: `a857fadd7da2842f2d19d68fb885481ae9a92f68`. This note preserves the complete posterior instead of summing its cumulants. It derives an exact binary-noise dissipation identity, the resulting source-sensitive spectral criterion, and a full even spectral-gap theorem for latent-sign product mixtures. In particular, noised overlap observations on finite stars and disjoint unions of stars have an even gap at least 5/4 when the weighted overlap covariance norm is at most 1/4. Arbitrary critical cubic graphs are not covered by that gap theorem.

## 1. Complete binary-noise flow

Let X be an arbitrary finite sign vector, let H be square-integrable with E H=0, and use independent binary sign noise of common mean sqrt(q), 0<q<1. Write U_q=X eta, let p_q be its strictly positive probability law, and put

\[
 f_q(u)=\mathbb E[H\mid U_q=u],\qquad I_H(q)=\mathbb E_{p_q}f_q^2.
\]

For u^i obtained by flipping coordinate i, define the arithmetic-conductance Dirichlet form

\[
 \mathcal E_q(f)=\frac14\sum_i\mathbb E_{p_q}[f(U_q^i)-f(U_q)]^2.
 \tag{1}
\]

The argument of the expectation in (1) uses the deterministic bit flip, not a new random channel output. The generator of this form is

\[
 \mathcal L_q f(u)=\sum_i\frac{p_q(u)+p_q(u^i)}{4p_q(u)}[f(u^i)-f(u)].
 \tag{2}
\]

It is reversible for p_q, with the displayed arithmetic edge conductance. Its rates are not the usual heat-bath rates, and this distinction is retained below.

**Theorem 1 (exact dissipation).** For every 0<q<1,

\[
 \boxed{q I_H'(q)=\mathcal E_q(f_q).}
 \tag{3}
\]

No Ising or sign-symmetry hypothesis is required.

**Proof.** Relative to uniform signs write the output density and centered target-mass density as P_t and N_t, with sqrt(q)=exp(-t). Both obey the *uniform* sign-flip semigroup equation with generator A=(1/2) sum_i (flip_i-I). The information is E_unif N_t^2/P_t. Differentiate this finite expression. For each unordered neighboring output pair u,v, its contribution is

\[
 -\frac12[P_t(u)+P_t(v)][f_t(u)-f_t(v)]^2.
\]

Equivalently dI/dt=-(1/2) sum_i E_{p_t}(f_t(U^i)-f_t(U))^2=-2 E_q(f_q). Since dq/dt=-2q, (3) follows. Positivity of P_t for t>0 justifies the differentiations. QED.

### Exact Gram representation without a worst inverse norm

For Walsh features U_S, put m_S(q)=E U_S. On any family of nonempty subsets,

\[
 \mathcal C_{S,T}=m_{S\triangle T}-m_Sm_T,
 \qquad \mathcal D_{S,T}=|S\cap T|m_{S\triangle T}.
 \tag{4}
\]

These are exactly the covariance and Dirichlet matrices. In particular, for the centered Walsh polynomial with coefficients a, Var f=a^T Ccal a and E_q(f)=a^T Dcal a. They obey

\[
 \mathcal D_{S,T}=
 \frac{|S|+|T|}{2}\mathcal C_{S,T}-q\frac{d}{dq}\mathcal C_{S,T}.
 \tag{5}
\]

Use m_S(q)=q^(|S|/2) E X_S to verify (5). Constants are removed by centering; omitting the empty feature from an *uncentered* inverse would not be equivalent. For a sign-symmetric input, the complete even gap is the least generalized Rayleigh quotient of (Dcal,Ccal) on all nonempty even subsets. Their number grows exponentially, so (4) is not a claim of an efficient critical-volume diagonalization.

## 2. Relation to the heat-bath form

For a coordinate i, conditioning on all other outputs gives

\[
 \mathbb E[U_i\mid U_{-i}]=\sqrt q\,\mathbb E[X_i\mid U_{-i}],
 \qquad |\mathbb E[U_i\mid U_{-i}]|\le\sqrt q.
\]

Let E_q^HB(f)=sum_i E Var(f|U_{-i}). On a two-value conditional fiber with mean m, the ratio of the contribution to (1) to its heat-bath contribution is 1/(1-m^2). Hence

\[
 \boxed{\mathcal E_q^{\rm HB}\le\mathcal E_q\le(1-q)^{-1}\mathcal E_q^{\rm HB}.}
 \tag{6}
\]

The comparison is dimension-free. It also holds on the even sector when the input is sign-symmetric. Thus a heat-bath even-gap lower bound implies the corresponding arithmetic-gap lower bound; the converse loses at most the factor 1-q. Equation (6) does not by itself prove either gap is large. Weak individual conditional biases are not asserted to imply independence of all outputs.

## 3. A binary even-gap criterion for the actual source information

For a globally sign-symmetric p_q, define

\[
 \lambda_{\rm ev}^{\rm bin}(q)=
 \inf_{f(-u)=f(u),\ \operatorname{Var}f>0}
 \frac{\mathcal E_q(f)}{\operatorname{Var}_{p_q}f}.
 \tag{7}
\]

The infimum of an empty variational class is +infinity. For an even conditional target mean, (3) implies

\[
 q I_H'(q)\ge\lambda_{\rm ev}^{\rm bin}(q)I_H(q).
\]

If lambda_ev>=gamma on [q_0,T], integration yields

\[
 \boxed{I_H(q_0)\le(q_0/T)^\gamma I_H(T)
                 \le(q_0/T)^\gamma\operatorname{Var}H.}
 \tag{8}
\]

Only this window is required; no gap estimate on (0,q_0) is assumed. The source-specific quotient E_q(f_q)/I_H(q) can replace lambda_ev in this implication.

For the finite Ising application use the existing notation

\[
 V=\mathbb EM^2,\quad D_4=3V^2-\mathbb EM^4,\quad
 A=\sum_{i\in D}(\mathbb E[M\sigma_i])^4,\quad
 B=\|(G(i,j)^2)_{i,j\in D}\|,\quad r=A/(BV^2).
\]

All source weights are nonnegative. Coordinate likelihoods preserve posterior FKG, giving D_4>=2(I_o-I_e), as proved in [the binary source note](binary-ising-source-reduction.md). Odd linear regression has the sharper denominator 1-q+qB and in particular I_o>=qA/(1+qB). Also Var(M^2)<=2V^2 by the finite fourth-point inequality. Thus if 0<alpha<tau<B and lambda_ev>=gamma>1 on [alpha/B,tau/B], then

\[
 \boxed{\frac{D_4}{V^2}\ge
 \frac{2\alpha r}{1+\alpha}-4(\alpha/\tau)^\gamma.}
 \tag{9}
\]

For r>=c>0, take alpha=min{1,tau/2,(c tau^gamma/8)^(1/(gamma-1))}; the lower bound is at least c alpha/2. No Gaussian tail approximation or independent-factor inverse norm is used.

Conversely, suppose r_N>=c and D_4,N/V_N^2 tends to zero. For each delta>0, fix a sufficiently small alpha relative to c,tau,delta. At some q_N in [alpha/B_N,tau/B_N],

\[
 \lambda_{\rm ev}^{\rm bin}(q_N)
 \le\frac{\mathcal E_{q_N}(f_{q_N})}{I_e(q_N)}\le1+\delta.
 \tag{10}
\]

Indeed, if the source quotient exceeded 1+delta everywhere, (8) would contradict I_e(alpha/B)>=alpha c V^2/(1+alpha)-D_4/2 and I_e(tau/B)<=2V^2 once 2(alpha/tau)^(1+delta)<alpha c/[2(1+alpha)]. The denominator is then positive throughout the window by monotonicity of information. This is a necessary property of a hypothetical branch, not a proof that it occurs.

The previously checked critical bubble theorem supplies B_N to infinity for infinite-state cubic observation windows. It does not supply the gap in (7) or the source ratio. Equation (9) is therefore a conditional critical-model criterion, not the completed non-Gaussianity step.

## 4. A complete even-gap theorem for one latent sign

Let R be a fair sign and Z_1,...,Z_n be independent signs of means a_i in (-1,1), independently of R. Let p be the law of U_i=R Z_i, and put A_0=sum_i a_i^2. Define E_p by the arithmetic form (1), with p in place of p_q.

**Theorem 2.** If A_0<=1/4, then for every even function f on the entire output cube,

\[
 \boxed{\mathcal E_p(f)\ge(2-3A_0)\operatorname{Var}_p f
                   \ge\frac54\operatorname{Var}_p f.}
 \tag{11}
\]

For arbitrary functions, E_p(f)>=(1-A_0) Var_p f. The theorem covers the full finite function space, with no degree truncation. It permits signed a_i, vanishing a_i and arbitrarily many coordinates.

### A weak-bias hidden-sign estimate

Let v_i=1-a_i^2 and L=sum_i c_i(Z_i-a_i), with arbitrary real c_i. For A_0<=1/4,

\[
 \boxed{\operatorname{Var}\mathbb E[L\mid U]\le
          3 A_0\sum_i c_i^2v_i.}
 \tag{12}
\]

Here is a complete proof of the needed weak-bias version. Relative to uniform output signs, the density is

\[
 P(u)=\tfrac12\left[\prod_i(1+a_i u_i)+\prod_i(1-a_i u_i)\right]
 \ge\sqrt{\prod_i(1-a_i^2)}\ge\sqrt{1-A_0}.
\]

The centered target-mass numerator has Walsh coefficient on nonempty even S equal to sum_{i in S} c_i v_i product_{j in S minus i} a_j. Parseval followed by Cauchy--Schwarz within each coefficient bounds its squared uniform norm by

\[
 \sum_i c_i^2v_i^2
 \sum_{\varnothing\ne T\subseteq D\setminus\{i\}}(1+|T|)\prod_{j\in T}a_j^2
 \le2e^{A_0}A_0\sum_i c_i^2v_i.
\]

The last step uses product(1+a_j^2)<=exp(sum a_j^2), and v_i^2<=v_i. Dividing by the density lower bound gives coefficient 2e^(A_0)/sqrt(1-A_0). On [0,1/4] it is less than 3: its square is at most (16/3)e^(1/2), and e^(1/2)<=33/20<27/16 by the exponential series with the tail after its quadratic term bounded geometrically. This proves (12).

### Removing the first product-chaos component

Let mu be the product law of Z. For even f, f(RZ)=f(Z), so Var_p f=Var_mu f. Its bit-flip squared differences are also even, hence E_p(f)=E_mu(f). In the orthonormal biased product basis, write f=sum_S fhat_S product_{i in S}(Z_i-a_i)/sqrt(v_i). Product heat-bath diagonalization gives

\[
 \mathcal E_p(f)\ge\mathcal E_\mu^{\rm HB}(f)
 =\sum_{S\ne\varnothing}|S|\widehat f_S^2
 \ge2\operatorname{Var}_p f-\sum_i\widehat f_{\{i\}}^2.
 \tag{13}
\]

The first-level mass is controlled by (12). For every linear L as above, evenness and conditional expectation give

\[
 \operatorname{Cov}_\mu(f,L)^2
 =\operatorname{Cov}(f(U),\mathbb E[L\mid U])^2
 \le3A_0\operatorname{Var}_p f\,\operatorname{Var}_\mu L.
\]

Taking the supremum over L proves sum_i fhat_{i}^2<=3A_0 Var_p f. Substitution in (13) proves (11). This argument controls arbitrary even functions, including posterior functions with arbitrarily high polynomial degree.

For the full gap, let m(U)=E[R|U]. Successively observing the independent binary channels for R gives E m^2<=A_0, by the gain formula a_i^2(1-z^2)^2/(1-a_i^2z^2)<=a_i^2. Therefore Var_R E[f(U)|R]=Cov(f,R)^2<=A_0 Var_p f. Product Poincare conditional on R yields E_p(f)>=E Var(f|R)>=(1-A_0)Var_p f. QED.

## 5. Stars, independent blocks and spectator spectra

For Ising overlap observations on a star with hub overlap R, noised leaves have independent conditional means a_i=sqrt(q_i) tanh(K_i)^2. If the hub is observed, its mean is a_0=sqrt(q_0). Let Lambda(q)=||diag(sqrt(q)) C diag(sqrt(q))|| on the actual observation set. The weighted covariance is aa^T plus a nonnegative diagonal matrix, so A_0=||a||^2<=Lambda(q). Thus

\[
 \boxed{\Lambda(q)\le\tfrac14\quad\Longrightarrow\quad
 \lambda_{\rm ev}^{\rm bin}\ge2-3\Lambda(q)\ge\tfrac54.}
 \tag{14}
\]

The result permits hub omission or noisy hub observation, heterogeneous couplings and strengths, arbitrary source support, and every output function. It is a full binary output gap, not a conclusion about the latent Ising dynamics or the Gaussian output gap.

For independent sign-symmetric blocks, the arithmetic generator is the sum of the block generators. Each block decomposes into even and odd parity sectors. If lambda_j^+ is its nonconstant even gap and lambda_j^- its odd gap, the exact full even gap of the product is

\[
 \boxed{\lambda_{\rm ev}(\otimes_jp_j)
 =\min\left\{\min_j\lambda_j^+,\ \min_{j<k}(\lambda_j^-+\lambda_k^-)\right\}.}
 \tag{15}
\]

This follows by the finite self-adjoint product eigenbasis: a global even eigenfunction has either a nonconstant even block or an even number of odd blocks, and more than two positive odd eigenvalues cannot lower the minimum. Empty sectors have gap +infinity. In particular independent latent-sign blocks with max_j A_j<=1/4 have complete even gap at least 2-3 max_j A_j. This covers disjoint unions of noised Ising stars, with no penalty for the number of components. Dependent branches or random cluster geometries are not independent blocks and are not covered by (15).

For m independent identical Ising edges under binary observations, put r=q tanh(K)^2. A two-coordinate block has law (1+r u v)/4 and exact gaps

\[
 \lambda^-=(1+r)^{-1},\qquad \lambda^+=2/(1-r^2).
\]

The odd modes are u+v and u-v, with quotients 1/(1+r) and 1/(1-r); the even mode is uv-r. Formula (15) gives global even gap 2/(1+r) for m>=2. It stays strictly above one, independently of m, although the raw even-feature inverse norm is (1-r)^(-m). This is an explicit spectral demonstration of spectator cancellation, not a new bound on that bad inverse norm.

The [square-free star obstruction](squarefree-source-bound.md) has qB=1/4, so (14) gives it a full even gap at least 5/4 despite its divergent source-cumulant majorant. Collective normalization can therefore be retained successfully in this class. It cannot be replaced by termwise control of all distinct-site cumulants.

## 6. What remains for the fixed cubic model

The finite flow identity and criterion (9) apply to its actual marginals. The positive gap theorem applies only to the explicitly stated latent-sign/product-block classes. On a general Ising graph there are correlated hidden modes and fluctuating component geometry. Conditioning on that geometry changes the even target's conditional mean and introduces an extra variance term; the one-sign proof's equality Var_p f=Var_mu f does not survive automatically. The star proof must not be iterated through source-bearing junctions without controlling that term.

A uniform critical even-gap window, or a source-specific lower bound on E_q(f_q)/I_e(q), remains to be proved. It would yield the stated non-Gaussianity implication with a suitable positive source ratio. It would not by itself prove pure-power normalization, uniqueness of the full scaling limit, or special conformal covariance.

## Verification

`checks/check_binary_spectral_flow.py` compares exact derivatives of complete output probability/target tables with bit-flip Dirichlet sums. It checks both even and odd Ising targets, an asymmetric non-Ising example, heat-bath comparison, complete Walsh Gram identities, complete parity-matrix inequalities for latent-sign blocks, products of these blocks, and the exact independent-edge spectra with equality witnesses. Rational non-Gaussianity constants are also checked. The helper's original-spin and exact PSD routines are from the immediately preceding, independently formulated square-free test. Both script hashes are recorded. The all-size gap proof is (12)--(15), not an extrapolation of the finite matrices. Evidence is full derivation, self-review and exact regression checks; no independent-agent, formal-proof or literature-wide novelty claim is made.
