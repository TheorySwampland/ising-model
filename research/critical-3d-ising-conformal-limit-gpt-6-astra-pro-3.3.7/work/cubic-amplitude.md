# Bounded magnetic response of the orthogonal local force

**Unit:** Ising 3.3.7.  
**Batch:** 006.  
**Author:** cubic_amplitude006; the actual positive-source experiment in Section 7 was suggested by root during the independent investigation.  
**Date:** 2026-10-09 UTC.  
**Research snapshot:** `4c5ab3950fe35f0e3679c61fe2e936183966ab2c`.  
**Status:** mathematical draft complete; independent review pending. The complete original problem remains open.

## 1. Outcome and precise model

All expectations without a subscript are in the exact infinite-volume free critical, zero-field, unit nearest-neighbor Ising state on the full lattice \(\mathbb Z^3\), denoted by \(\mu\). Scales \(N\ge1\) are real. Define
\[
 w_N(x)=e^{-|x|^2/(2N^2)},\quad
 F_N=\sum_xw_N(x)\sigma_x,\quad
 V_N=EF_N^2,\quad Y_N=F_N/\sqrt{V_N}.
 \tag{CA1}
\]
Let \(H=-L\) be the original rate-one heat-bath generator and set
\[
 m_x=\tanh\!\left(\beta_c\sum_{y\sim x}\sigma_y\right),\qquad
 f_x=\sigma_x-m_x=H\sigma_x,\qquad B_x=1-\sigma_xm_x.
 \tag{CA2}
\]
The zero-field definition of \(f_x\) is kept when applying the magnetic source below. It is not replaced by a conditionally centered force for the tilted measure.

Write
\[
 d_N=E[Y_NHY_N],\quad u_N=E(HY_N)^2,\quad
 \lambda_N=d_N/\sqrt{u_N},\quad
 \alpha_N=d_N/\sqrt{u_N-d_N^2},
\]
\[
 X_N=HY_N/\sqrt{u_N},\qquad
 R_N=\frac{HY_N-d_NY_N}{\sqrt{u_N-d_N^2}}
     =\frac{X_N-\lambda_NY_N}{\sqrt{1-\lambda_N^2}}.
 \tag{CA3}
\]
For all sufficiently large real \(N\), these variables are well-defined, have variance one, \(ER_NY_N=0\), and
\[
 cN^{-1}\le\lambda_N\le CN^{-1/2},\qquad
 \alpha_N=\lambda_N/\sqrt{1-\lambda_N^2}\asymp\lambda_N.
 \tag{CA4}
\]
The constants are positive, independent of \(N\), and concern the actual original state.

The main new result is a first-order expansion at the *vanishing* coupling scale \(\alpha_N\). Let
\[
 M_N(z)=Ee^{zY_N},\qquad
 J_N=\Gamma(A_{b_N},X_N),\qquad
 A_{b_N}=\sum_xb_{N,x}\sigma_x,\quad
 b_{N,x}=w_N(x)/\sqrt{E(HF_N)^2},
\]
\[
 C_N(z)=E[(J_N-1)e^{zY_N}].
 \tag{CA5}
\]
Thus \(HA_{b_N}=X_N\) and \(EJ_N=1\). The coefficient \(J_N\) is generally signed. For every compact set of \((s,z)\in\mathbb R\times\mathbb C\), uniformly on that set and all sufficiently large real \(N\),
\[
\boxed{
 Ee^{isR_N+zY_N}
 =e^{-s^2/2}\left[
    M_N(z)+is\alpha_N\{zM_N(z)-M_N'(z)\}
      -\frac{s^2}{2}C_N(z)\right]
   +O(\alpha_N N^{-1/2}).}
 \tag{CA6}
\]
Here \(C_N(z)=O(N^{-1})\), but it is not asserted to be \(o(\alpha_N)\). This even-in-force variance-modulation term has therefore been retained. Its cancellation for a sine test gives the bounded magnetic response theorem in Section 7:
\[
\boxed{
 \frac{E_{N,h}\sin(sR_N)}{\alpha_N}
  =s e^{-s^2/2}\{h-m_N(h)\}+O_{s,h}(N^{-1/2}),}
 \tag{CA7}
\]
where
\[
 \frac{d\mu_{N,h}}{d\mu}=\frac{e^{hY_N}}{M_N(h)},\qquad
 m_N(h)=E_{N,h}Y_N=\frac{M_N'(h)}{M_N(h)}.
 \tag{CA8}
\]
For fixed \(h>0\), this is the actual inhomogeneous magnetic field \(h\,w_N(x)/\sqrt{V_N}\) applied to the original Gibbs state. The tilted expectation is used as an experiment; the non-Gaussianity parameter below is always that of the original zero-field source.

For \(D_N=3-EY_N^4\), the already approved Lee–Yang product implies
\[
 \frac{h^3D_N}{6(1+h^2/2)}
 \le h-m_N(h)\le\frac{h^3D_N}{6}.
 \tag{CA9}
\]
Consequently the rescaled bounded response in CA7 has an explicit positive comparison with \(D_N\), up to an error tending to zero. No independent positive lower bound for either quantity has been proved. The retained advance is the uniform order-\(\alpha_N\) joint expansion and the actual bounded-probe experiment, not a claim that an equivalent amplitude certificate closes the original problem.

Two estimates make this expansion possible. Every fixed bounded *even* local observation has a weighted averaging error \(O(N^{-1})\), improving the previous general-local \(O(N^{-1/2})\) bound. The inherited cubic force identity also acquires the more source-sensitive error
\[
\boxed{
 \left|
 \frac{E[R_N(Y_N^3-3Y_N)]}{\alpha_N}-D_N
 \right|
 \le C\frac{\Xi(N)}{N^3}\le\frac C N,\qquad
 \Xi(N)=\sum_xe^{-|x|^2/(4N^2)}G(x).}
 \tag{CA10}
\]
The new proof of this sharper bound is in Section 4. All source sums are treated at fixed \(N\) before any scale limit.

## 2. A self-contained two-crossing covariance estimate

This section records classical random-current and Gaussian-domination mechanisms with all details needed for the subsequent new estimates. No novelty is claimed for switching or Gaussian domination as general correlation inequalities.

Start on an arbitrary finite graph with nonnegative pair couplings and zero field. Put
\[
 Z_A=\sum_{\partial n=A}w(n),\qquad
 w(n)=\prod_e K_e^{n_e}/n_e!,\qquad G_A=Z_A/Z_\varnothing.
\]
Expanding every interaction exponential and summing spins gives
\(G_A=E\sigma_A\). This remains meaningful if a source numerator vanishes. All current sums below converge absolutely, and no division by a possibly zero source correlation is used.

For a total current \(n\), let \(\mathcal F_B\) mean that each connected component of its positive-edge multigraph contains an even number of vertices of \(B\). Equivalently, that multigraph has a subgraph with boundary \(B\). For any function \(Q\) of the total current,
\[
 \sum_{\partial n_1=A,\,\partial n_2=B}
  w(n_1)w(n_2)Q(n_1+n_2)
 =\sum_{\partial n_1=A\triangle B,\,\partial n_2=\varnothing}
  w(n_1)w(n_2)Q(n_1+n_2)
             \mathbf1_{\mathcal F_B}(n_1+n_2).
 \tag{CA11}
\]
Here and below the formulas are first used for nonnegative or bounded \(Q\).

**Counting proof.** Fix the occupation number of every edge in the total current, and label its individual copies. Assigning a subset of those copies to red, with the rest blue, counts a factor \(\prod_e\binom{n_e}{n_{1,e}}\). Every such coloring has the same underlying weight \(\prod_e K_e^{n_e}/n_e!\). If \(\mathcal F_B\) fails, a blue subgraph of boundary \(B\) is impossible. If it holds, choose any fixed subgraph of boundary \(B\) in this labeled multigraph and interchange red and blue on its edges. This is an involutive bijection between the two source-coloring classes in CA11. Summing first over colorings and then total occupation numbers proves CA11. This proves precisely the same-graph switching statement needed here.

For an even set \(S\) and any \(x\in S\), a current of source \(S\), together with a sourceless current, connects \(x\) to at least one other point \(y\in S\). A union bound and CA11 with \(B=\{x,y\}\) give
\[
 G_S\le\sum_{y\in S\setminus\{x\}}G(x,y)G_{S\setminus\{x,y\}}.
 \tag{CA12}
\]
Induction yields the Gaussian upper pairing bound
\[
 G_S\le\sum_{\pi\text{ pairing of }S}\prod_{\{x,y\}\in\pi}G(x,y).
 \tag{CA13}
\]

### Lemma CA1: two even local sets

Let \(A,B\) be disjoint, nonempty, even finite sets, and let
\(r=\max_{a\in A,b\in B}G(a,b)\). Then
\[
\boxed{
 0\le\operatorname{Cov}(\sigma_A,\sigma_B)
 \le |A||B|\,(|A|+|B|-3)!!\,r^2.}
 \tag{CA14}
\]

**Proof.** CA11 gives
\[
 \operatorname{Cov}(\sigma_A,\sigma_B)
 =\frac1{Z_\varnothing^2}
 \sum_{\partial n_1=A\cup B,\,\partial n_2=\varnothing}
 w(n_1)w(n_2)\mathbf1_{\mathcal F_B^c}(n_1+n_2).
 \tag{CA15}
\]
Every component contains an even number of total sources. On \(\mathcal F_B^c\), some component therefore contains an odd number of both \(A\) and \(B\) vertices. It connects at least one \(a\in A\) to one \(b\in B\). Union over these choices and switch \(\{a,b\}\) to obtain
\[
 \operatorname{Cov}(\sigma_A,\sigma_B)
 \le\sum_{a\in A,b\in B}G(a,b)
                    G_{(A\cup B)\setminus\{a,b\}}.
 \tag{CA16}
\]
In every Gaussian pairing of the remaining vertices, the odd set \(A\setminus\{a\}\) must have at least one pair to the odd set \(B\setminus\{b\}\). That factor is at most \(r\); all other two-point factors lie in \([0,1]\). There are \((|A|+|B|-3)!!\) such pairings. Apply CA13 to CA16. Nonnegativity is already present in CA15. \(\square\)

No assertion of two independent paths or of a BK inequality has entered this argument. The second crossing is obtained after the first switching by the parity of a Gaussian pairing.

### Lemma CA2: one even local set and two spins

For every finite even set \(A\) and arbitrary vertices \(y,z\),
\[
\boxed{
 0\le\operatorname{Cov}(\sigma_A,\sigma_y\sigma_z)
 \le\sum_{\substack{i,j\in A\\i\ne j}}
      G(i,y)G(j,z)G_{A\setminus\{i,j\}}.}
 \tag{CA17}
\]
An empty right side has value zero.

**Proof.** If \(y,z\) are distinct and outside \(A\), the current formula CA15, with \(B=\{y,z\}\), has indicator that \(y\) and \(z\) are not connected. The component of \(y\) must then contain some \(i\in A\). Union over \(i\), switch \(\{y,i\}\), and drop the remaining constraint. This bounds the covariance by
\(\sum_{i\in A}G(i,y)G_{(A\setminus\{i\})\cup\{z\}}\).
Apply the one-step inequality CA12 at \(z\) to obtain CA17.

If \(y=z\), the covariance is zero. If \(y\in A,z\notin A\), discard the nonnegative product subtracted in the covariance and apply CA12 at \(z\) to \(G_{(A\setminus\{y\})\cup\{z\}}\); its upper bound is precisely the sub-sum \(i=y\) on the right of CA17. If only \(z\) lies in \(A\), use the symmetric argument. If distinct \(y,z\) both lie in \(A\), the covariance is at most \(G_{A\setminus\{y,z\}}\), which is one term of the right side, since \(G(y,y)=G(z,z)=1\). Nonnegativity follows from switching in all cases, with symmetric difference for the source. \(\square\)

Both lemmas pass to the prescribed infinite free state by taking finite free boxes to infinity while retaining the finitely many marked sites. These are inequalities of finitely many spin correlations; no infinite-current connectivity event or boundary identification is needed for this passage.

## 3. Even local averaging at rate \(N^{-1}\)

The adopted nearest-neighbor MMS comparison, already checked in [cluster-compensation.md](cluster-compensation.md), CC8, is
\(G(x)\le G(y)\) whenever \(3|y|_\infty\le|x|_\infty\). Combining it with the critical free-state infrared consequence \(\chi_R\le CR^2\), proved with the boundary passage in [local-noise.md](local-noise.md), LN1–LN2, gives
\[
 G(x)\le\frac{C}{1+|x|_\infty}.
 \tag{CA18}
\]
Indeed, for \(|x|_\infty\ge6\), average the MMS inequality over the box of radius \(\lfloor|x|_\infty/3\rfloor\), whose volume is bounded below by a positive multiple of \(|x|_\infty^3\). The bounded remaining distances can be absorbed in the constant. This uses no strict anomalous exponent.

Let \(B,C\) be bounded local real functions even under simultaneous spin reversal, and let \(B_x,C_y\) be their translates. Their finite Walsh expansions contain only even spin monomials. At separations larger than twice the support diameter, apply CA14 to each nonconstant pair of monomials and use CA18 for its cross factors. At the finitely many remaining separations use boundedness. Therefore
\[
\boxed{
 |\operatorname{Cov}(B_x,C_y)|
 \le C_{B,C}(1+|x-y|_\infty)^{-2}.}
 \tag{CA19}
\]
Walsh coefficients can have either sign. They are taken in absolute value in the upper bound; no positivity of the local observation is required.

### Proposition CA3

Suppose deterministic real weights obey
\[
 |q_{N,x}|\le A N^{-3}(1+|x|_\infty/N)^{-M},\qquad M>3.
 \tag{CA20}
\]
For every fixed bounded even local \(B\),
\[
\boxed{
 \left\|\sum_xq_{N,x}(B_x-EB)\right\|_2
 \le C_{B,A,M}N^{-1}.}
 \tag{CA21}
\]
The assertion also holds for a fixed finite sum of different local observations and shifted profiles.

**Proof.** The elementary convolution bound used in LN6 gives
\[
 \sum_x e_N(x)e_N(x+z)
 \le C N^{-3}(1+|z|_\infty/N)^{-M},\qquad
 e_N(x)=N^{-3}(1+|x|_\infty/N)^{-M}.
\]
By CA19, the variance is bounded by
\[
 C N^{-3}\sum_z(1+|z|_\infty/N)^{-M}
                         (1+|z|_\infty)^{-2}.
\]
The inner box contributes \(O(N^{-2})\), since its unsmoothed sum is \(O(N)\). The annulus at radius \(2^jN\) contributes at most
\(CN^{-2}2^{j(1-M)}\). Sum the convergent series and take a square root. Fixed-\(N\) absolute summability and boundedness justify the covariance expansion by finite truncation. A finite sum of families uses the triangle inequality in \(L^2\). \(\square\)

This closes, for the specified zero-field state and fixed even local observations, the two-crossing candidate left open in Section 8 of the preceding local-noise note. No claim is made for arbitrary local observations with an odd component, where the earlier \(N^{-1/2}\) estimate remains the available statement.

## 4. Sharper correction in the inherited cubic identity

For any fixed bounded even local \(B\) supported in \(K\), its Walsh expansion and CA17 imply, for the positive source \(Y_N=\sum_y a_{N,y}\sigma_y\),
\[
 |\operatorname{Cov}(B_x,Y_N^2)|
 \le C_B\max_{i\in K}
       \left(\sum_y a_{N,y}G(x+i-y)\right)^2.
 \tag{CA22}
\]
To see this, expand \(Y_N^2\) first for finite source truncations, apply CA17 to each monomial, use \(G_{A\setminus\{i,j\}}\le1\), and bound each product of two source convolutions by their maximum square. All terms in the majorant are nonnegative. The fixed-source \(\ell^1\) limit then gives CA22.

The convolution of \(G\) with the lattice Gaussian is positive definite, because its Fourier transform is the product of the positive spectral measure of \(G\) and the nonnegative Poisson-summed Gaussian. Its absolute value is maximized at zero. The already approved square-completion bounds give
\[
 cN^3\Xi(N)\le V_N\le CN^3\Xi(N),
\]
\[
 \sup_x\sum_y a_{N,y}G(x-y)
 \le \frac{\Xi(N/\sqrt2)}{\sqrt{V_N}}
 \le C\sqrt{\frac{\Xi(N)}{N^3}}.
 \tag{CA23}
\]
The infrared estimate also gives \(\Xi(N)\le CN^2\): split the weighted sum into dyadic annuli and apply \(\chi_R\le CR^2\). This bound and CA22 yield
\[
 |\operatorname{Cov}(B_x,Y_N^2)|
 \le C_B\frac{\Xi(N)}{N^3}\le C_B N^{-1},
 \tag{CA24}
\]
uniformly in the translate \(x\).

Put \(a_x=w_N(x)/\sqrt{V_N}\), \(S_N=\sum_xa_x^2\), \(\nu=E(1-m_0^2)\). The exact previous identity [spectral-bridge.md](spectral-bridge.md), SB28, is
\[
 \frac{E[R_N(Y_N^3-3Y_N)]}{\alpha_N}
 =D_N+3\operatorname{Cov}(K_N,Y_N^2)-2r_N,
\]
\[
 K_N=\frac{\Gamma(Y_N,Y_N)}{d_N}
    =\frac1{\nu S_N}\sum_xa_x^2 B_x,
 \qquad r_N=\frac{\sum_xa_x^4}{S_N}.
 \tag{CA25}
\]
The weights \(a_x^2/S_N\) are positive and sum to one. Since \(B_x\) is even and local, CA24 controls the covariance in CA25 by \(C\Xi(N)/N^3\). Also
\(r_N\le V_N^{-1}\le C/[N^3\Xi(N)]\le C\Xi(N)/N^3\), using \(\Xi(N)\ge1\). This proves CA10. CA25 itself is inherited and is not counted as a new identity.

## 5. Force coefficient and deterministic derivative control

The previously approved original-lattice force covariance and strict bulk coefficient in [spectral-bridge.md](spectral-bridge.md), SB1–SB11, give
\[
 E[f_xf_y]=\nu\mathbf1_{x=y}-q\mathbf1_{x\sim y},
 \qquad \kappa=\nu-6q>0,
\]
\[
 W_N:=E(HF_N)^2
 =\kappa\sum_xw_N(x)^2
   +q\sum_{x,j}[w_N(x+e_j)-w_N(x)]^2\asymp N^3.
 \tag{CA26}
\]
The critical susceptibility lower bound and Gaussian convolution give \(V_N\ge cN^4\); the infrared bound gives \(V_N\le CN^5\). Since
\[
 \lambda_N=\frac{\nu\sum_x w_N(x)^2}{\sqrt{V_NW_N}},
\]
these facts prove CA4. In particular \(\lambda_N\to0\), so \(u_N-d_N^2>0\) eventually. No approximation to an eigenfunction is used.

Suppress \(N\) temporarily. The exact local conditional calculus from the previous force note is
\[
 E[X_b F]=E\Gamma(A_b,F),\qquad
 \Gamma(A_b,F)=\sum_xb_x B_x\delta_xF,
 \quad \delta_xF=\frac{F(x+)-F(x-)}2.
 \tag{CA27}
\]
It holds for the fixed-source functions used below. Let
\[
 g_x=\delta_x X_b
   =b_x-\sum_{y\sim x}b_y\delta_xm_y,
 \qquad
 u_x=|b_x|+\tanh\beta_c\sum_{y\sim x}|b_y|.
\]
Then \(|g_x|\le u_x\). For the normalized Gaussian source, with
\(\delta_N=\sup_x|b_{N,x}|\),
\[
 \delta_N\le CN^{-3/2},\qquad
 \sum_x b_{N,x}^2\le1/\kappa,
 \qquad
 \sum_x|b_{N,x}|u_x^2\le C\delta_N,
 \qquad
 \sum_x|b_{N,x}|a_{N,x}^2\le C\delta_N.
 \tag{CA28}
\]
The last estimate uses \(\sum a_{N,x}^2\le C/N\le C\). The adjacency norm and Cauchy–Schwarz give the preceding bounds exactly as in EM5–EM6.

The force Stein coefficient has the explicit expansion
\[
 J_N=\sum_x b_{N,x}^2 B_x
       -\sum_{x,e:\,|e|_1=1}
             b_{N,x}b_{N,x+e}B_x\delta_xm_{x+e}.
 \tag{CA29}
\]
Every random factor is a translate of one of seven fixed bounded *even* local observations. The Gaussian coefficient products satisfy CA20, because \(W_N\asymp N^3\). The same is true of \(K_N\) in CA25. Consequently
\[
 EJ_N=EK_N=1,\quad
 \|J_N-1\|_2+\|K_N-1\|_2\le CN^{-1},
 \quad \|J_N\|_\infty+\|K_N\|_\infty\le C.
 \tag{CA30}
\]
For the mean of \(J_N\), apply CA27 to \(F=X_N\); its variance is one. The other mean is the definition of \(d_N\). Boundedness follows directly from \(B_x\le2\), \(\delta_xm_y\le\tanh\beta_c\), and the bounded coefficient square sum. Positivity of \(J_N\) is neither assumed nor needed.

Finite local support of each factor in CA29 also gives the deterministic bound
\[
 \sum_z\sup_\sigma|\delta_zJ_N(\sigma)|\le C,
 \qquad
 \sum_z|b_{N,z}|\sup_\sigma|\delta_zJ_N(\sigma)|
        \le C\delta_N\le CN^{-3/2}.
 \tag{CA31}
\]
Indeed each local factor has a fixed finite sum of coordinate oscillations, and the sum of the absolute coefficient weights in CA29 is bounded by a constant times \(\sum b_{N,x}^2\). This deterministic derivative estimate is additional to self-averaging.

Finally, the common spatial profile gives an exact identity:
\[
 \Gamma(A_{b_N},Y_N)=\lambda_N K_N.
 \tag{CA32}
\]
It follows by substituting \(b_{N,x}=w_N(x)/\sqrt{W_N}\), \(a_{N,x}=w_N(x)/\sqrt{V_N}\), and the definitions of \(d_N,\lambda_N\). A different force profile would give a different cross coefficient; CA32 is not asserted for arbitrary unrelated sources.

## 6. Uniform complex-source expansion

The source Lee–Yang envelope \(Ee^{tY_N}\le e^{t^2/2}\) holds for every real \(t\). It implies uniform bounds on \(E|Y_N|^r e^{H|Y_N|}\) for every fixed \(H,r\). For example, \(Ee^{H|Y_N|}\le2e^{H^2/2}\), and a polynomial can be absorbed into a slightly larger exponential. Hence \(M_N\) and all its fixed derivatives are bounded uniformly on compact subsets of \(\mathbb C\).

For fixed compact bounds on \(|s|,|z|\), define
\[
 F_N(s,z)=Ee^{isX_N+zY_N},\qquad
 A_N(s,z)=E[(J_N-1)e^{isX_N+zY_N}].
 \tag{CA33}
\]
The necessary weighted estimates are
\[
 E[|J_N-1|e^{(\operatorname{Re}z)Y_N}]
 +E[|K_N-1|e^{(\operatorname{Re}z)Y_N}]
 \le C_zN^{-1},
 \tag{CA34}
\]
\[
 E[(J_N-1)^2e^{(\operatorname{Re}z)Y_N}]
 \le C_zN^{-3/2}.
 \tag{CA35}
\]
CA34 is Cauchy–Schwarz using CA30 and the exponential envelope. For CA35 use Hölder with exponents \(4/3,4\):
\[
 E[(J_N-1)^2e^{tY_N}]
 \le(E|J_N-1|^{8/3})^{3/4}
       (Ee^{4tY_N})^{1/4}
 \le C_t(E|J_N-1|^2)^{3/4}
 \le C_tN^{-3/2}.
\]
The middle step uses the uniform deterministic bound on \(J_N\). This loss from \(N^{-2}\) to \(N^{-3/2}\) is harmless because \(\lambda_N\ge c/N\). No unproved fourth-moment estimate for the local average under a tilt is being inserted.

### 6.1 Endpoint error and the two differential equations

At an endpoint configuration put \(U=isX_N+zY_N\), so
\(\delta_xU=isg_x+za_{N,x}\). The other endpoint differs from \(U\) by \(-2\sigma_x\delta_xU\). Taylor's integral remainder for the complex exponential gives
\[
 |\delta_xe^U-(\delta_xU)e^U|
 \le C_{s,z}(u_x+|a_{N,x}|)^2
                     e^{(\operatorname{Re}z)Y_N}.
 \tag{CA36}
\]
The constant is uniform in \(x,N\): the coefficient maxima in CA28 and \(\sup a_{N,x}\le CN^{-2}\) bound the exponential along the short chord. The imaginary fast component contributes no growth in modulus.

The exact discrete product rule is
\[
 \delta_x(VW)=V\delta_xW+W\delta_xV
                      -2\sigma_x\delta_xV\delta_xW,
 \tag{CA37}
\]
with both \(V,W\) evaluated at the actual endpoint. Apply it with \(V=J_N-1\), \(W=e^U\). CA28, CA31, CA36 and the exponential envelope bound the expected, \(\sum_xb_xB_x\)-weighted remainder by \(C_{s,z}\delta_N\). The term containing \(\delta_xJ_N\) itself also has expected absolute value at most \(C_{s,z}\delta_N\), by CA31. These are deterministic coefficient bounds before taking expectation; no signed carré is treated as a positive density.

Use CA27 on \(e^U\), multiply by \(i\), and invoke CA32–CA34. This gives
\[
 \partial_sF_N+(s-iz\lambda_N)F_N
       =-sA_N+O_{s,z}(\lambda_NN^{-1}+\delta_N).
 \tag{CA38}
\]
Applying CA27 to \((J_N-1)e^U\) instead yields
\[
 \begin{split}
 \partial_sA_N+sA_N
  ={}&-sE[(J_N-1)^2e^U]
       +iz\lambda_NE[(J_N-1)K_Ne^U]\\
     &+iE[\Gamma(A_{b_N},J_N)e^U]
       +O_{s,z}(\delta_N).
 \end{split}
 \tag{CA39}
\]
CA30–CA35 and the just-proved derivative bound imply
\[
 |\partial_sA_N+sA_N|
     \le C_{s,z}(N^{-3/2}+\lambda_NN^{-1}).
 \tag{CA40}
\]
All bounds are uniform on compact \((s,z)\) sets. Differentiation in \(s\) is legitimate: at fixed \(N\) every variable is bounded, and the force exponential estimate of EM7 supplies additional uniform moment control if desired. Fixed-source truncation justifies CA27 for each function before the scale limit.

### 6.2 Solving the equations

Since \(A_N(0,z)=C_N(z)\), integration of CA40 gives
\[
 A_N(s,z)=e^{-s^2/2}C_N(z)
                  +O_{s,z}(N^{-3/2}+\lambda_NN^{-1}).
 \tag{CA41}
\]
Insert this into CA38 and use the integrating factor for \(s-iz\lambda_N\). Uniformly on compact sets,
\[
 \begin{split}
 F_N(s,z)=e^{-s^2/2}\bigg[
 e^{isz\lambda_N}M_N(z)
  -C_N(z)\int_0^s u e^{iz\lambda_N(s-u)}\,du\bigg]
 +O_{s,z}(N^{-3/2}+\lambda_NN^{-1}).
 \end{split}
 \tag{CA42}
\]
The integral orientation is the usual one if \(s<0\); the bounded integrating factors control either sign. By CA34, \(C_N(z)=O(N^{-1})\). Expanding only the deterministic factors in \(\lambda_N\) therefore gives
\[
 F_N(s,z)=e^{-s^2/2}\left[
    M_N(z)+isz\lambda_NM_N(z)-\frac{s^2}{2}C_N(z)\right]
 +O_{s,z}(\lambda_N^2+\lambda_NN^{-1}+N^{-3/2}).
 \tag{CA43}
\]

Set \(\mu_N=\sqrt{1-\lambda_N^2}\). The exact residual relation is
\[
 Ee^{isR_N+zY_N}
 =F_N\left(s/\mu_N,z-is\lambda_N/\mu_N\right).
 \tag{CA44}
\]
The arguments remain in a fixed compact set. Uniform analytic differentiation of \(M_N\) gives
\[
 M_N(z-is\lambda_N/\mu_N)
 =M_N(z)-is\lambda_NM_N'(z)+O_{s,z}(\lambda_N^2).
\]
Likewise \(C_N'(z)=E[(J_N-1)Y_Ne^{zY_N}]=O_z(N^{-1})\), by Cauchy–Schwarz and the uniform weighted moments. Hence replacing its shifted argument costs \(O_{s,z}(\lambda_N/N)\). Since \(\mu_N^{-1}=1+O(\lambda_N^2)\), CA43–CA44 give
\[
 Ee^{isR_N+zY_N}
 =e^{-s^2/2}\left[
 M_N(z)+is\lambda_N\{zM_N(z)-M_N'(z)\}
            -\frac{s^2}{2}C_N(z)\right]
 +O_{s,z}(\lambda_N^2+\lambda_NN^{-1}+N^{-3/2}).
 \tag{CA45}
\]
Finally CA4 implies
\[
 \frac{\lambda_N^2+\lambda_NN^{-1}+N^{-3/2}}{\alpha_N}
 \le C N^{-1/2},\qquad
 |\alpha_N-\lambda_N|=O(\lambda_N^3).
\]
This proves CA6. In particular the error after division by the vanishing coupling tends to zero on the complete real scale, including the borderline susceptibility growth permitted by the infrared bound. \(\square\)

## 7. Actual positive magnetic pulse and oscillatory certificate

For real \(h\), the quantities \(M_N(h),M_N'(h),C_N(h)\) are real. Taking imaginary parts of CA6 removes the entire variance-modulation term. Divide by \(M_N(h)\ge1\) to obtain CA7. The measure in CA8 exists at every fixed \(N\), since \(Y_N\) is a bounded absolutely summable source. Its Radon–Nikodym derivative changes the single-site Gibbs specification by the actual field \(h a_{N,x}\), so the pulse is on the original spatial Ising configuration, not on an auxiliary Gaussian channel.

The canonical product already justified for these exact positive sources in [zero-spectrum.md](zero-spectrum.md), equations (3)–(4), can be written as
\[
 M_N(z)=e^{g_Nz^2/2}\prod_j(1+\theta_{N,j}z^2),\qquad
 g_N+2\sum_j\theta_{N,j}=1,\quad
 D_N=12\sum_j\theta_{N,j}^2.
 \tag{CA46}
\]
Every \(\theta_{N,j}\in(0,1/2]\), with multiplicity; Gaussian mass is permitted. The convergent nonnegative sums justify logarithmic differentiation at real \(h\), giving
\[
 h-m_N(h)
 =2h^3\sum_j\frac{\theta_{N,j}^2}{1+\theta_{N,j}h^2}.
 \tag{CA47}
\]
For \(h>0\), use \(1\le1+\theta_{N,j}h^2\le1+h^2/2\) to obtain CA9. Therefore for each fixed \(s,h>0\),
\[
\boxed{
 \frac{s e^{-s^2/2}h^3}{6(1+h^2/2)}D_N-C_{s,h}N^{-1/2}
 \le\frac{E_{N,h}\sin(sR_N)}{\alpha_N}
 \le\frac{s e^{-s^2/2}h^3}{6}D_N+C_{s,h}N^{-1/2}.}
 \tag{CA48}
\]
The raw bounded response tends to zero even if \(D_N\) has a positive gap, because \(\alpha_N\to0\). The signal is its explicitly normalized coefficient. A positive lower bound for that coefficient is quantitatively equivalent to a positive fourth-deficit gap; this theorem does not supply either missing lower bound independently.

There is also a zero-field oscillatory version. Put \(\phi_N(t)=M_N(it)=E\cos(tY_N)\). From CA6 and oddness in the force parameter,
\[
\boxed{
 \frac{E[\sin(sR_N)\sin(tY_N)]}{\alpha_N}
 =s e^{-s^2/2}\{t\phi_N(t)+\phi_N'(t)\}
                         +O_{s,t}(N^{-1/2}).}
 \tag{CA49}
\]
For \(0<t<\sqrt2\), CA46 gives a positive product and
\[
 -\{t\phi_N(t)+\phi_N'(t)\}
 =2t^3\phi_N(t)\sum_j
                  \frac{\theta_{N,j}^2}{1-\theta_{N,j}t^2}.
\]
Since \(1-t^2/2\le\phi_N(t)\le1\) (the lower bound also follows from \(\cos u\ge1-u^2/2\)),
\[
 \frac{t^3(1-t^2/2)}6 D_N
 \le-\{t\phi_N(t)+\phi_N'(t)\}
 \le\frac{t^3}{6(1-t^2/2)}D_N.
 \tag{CA50}
\]
Thus a negative correlation between two bounded odd probes detects the same amplitude, with controlled order-\(\alpha_N\) error. CA48 is the more direct real-source experimental formulation. Root independently checked the Lee–Yang brackets and suggested that real-source formulation; the uniform complex-source proof above includes both.

## 8. Candidate decision and remaining gap

The investigation first considered a direct conditional Edgeworth correction. The previous leading force CLT and independence statement have an error too large, on their own, to justify division by \(\alpha_N\). Repeating that CLT would not address the missing amplitude. The decisive additional input is CA21 together with the deterministic derivative bound CA31; these permit a second, *coefficient-weighted* Stein equation.

Discarding \(C_N(z)\) from the entire first-order expansion would be unjustified. The proved bounds allow \(C_N(z)=O(N^{-1})\) and \(\alpha_N\asymp N^{-1}\). A strict anomalous-dimension input has not been assumed to force their ratio to zero. Taking an odd bounded force probe removes this even contribution by exact symmetry instead.

A direct universal sign for the signed coefficient \(J_N\) is not available and is unnecessary. The previous finite negative configuration is not rescanned here. The positive sign in CA48 comes from the actual scalar Lee–Yang product *after* the order-\(\alpha_N\) transfer has been proved; it does not originate in pointwise positivity of a carré or in a positive memory kernel.

The new estimates do not turn equivalence into a gap. In particular none of CA6, CA10, or CA48 prevents \(D_N\to0\). To advance non-Gaussianity beyond this batch, a useful new input would bound the actual positive-source response \(E_{N,h}\sin(sR_N)\) below by a positive multiple of \(\alpha_N\), or control the corresponding conditional force amplitude without substituting the already equivalent fourth deficit. Such a bound has not been established here.

The original fixed pure-power normalization, full real-mesh spin-field and all Schwartz mixed-moment convergence, non-Gaussianity, OS reconstruction and clustering, smooth off-diagonal kernels, and complete Möbius covariance remain open. The present theorems concern the specified Gaussian source and the explicitly defined original local force. No temporal process limit, stress tensor, or general-source expansion is asserted.

## 9. Source and verification record

The complete ENTRY.md, input/problem.md and input/README.md and the shared AGENTS.md were read. AGENTS2.md was not read. Existing published files and every other unit were left unmodified.

Adopted own-unit input, with exact use:

- [spectral-bridge.md](spectral-bridge.md), SB1–SB11: original force covariance, strict \(\kappa>0\), domain and fixed-\(\ell^1\) passage; SB28: inherited cubic identity CA25.
- [effective-memory.md](effective-memory.md), Sections 2–5: exact score/carré calculus, derivative bounds, and the positive-source exponential envelope. Its leading CLT is background; the new first-order expansion is proved directly above.
- [local-noise.md](local-noise.md), LN1–LN2: the infrared inequality and exact critical free-state passage, plus the explicitly proved convolution bound LN6. Its weaker general-local estimate is not substituted for CA21.
- [cluster-compensation.md](cluster-compensation.md), CC8: only MMS monotonicity is required here; CC10–CC11 and [scale-density.md](scale-density.md), Sections 2–3: Gaussian positive-definite convolution, \(V_N\asymp N^3\Xi(N)\), and the existing critical lower bound.
- [zero-spectrum.md](zero-spectrum.md), equations (2)–(4): positive-source Lee–Yang canonical product, exact source passage, and \(D_N=12\sum\theta_{N,j}^2\). The response bracket is differentiated and bounded explicitly in CA47–CA50.

Primary source freshly inspected: M. Aizenman and H. Duminil-Copin, *Marginal triviality of the scaling limits of critical 4D Ising and phi-four models*, [arXiv:1912.07973v4](https://arxiv.org/pdf/1912.07973), Section 3.1 through equation (3.7), and Section 5.1, Proposition 5.1 through equation (5.4). The former identifies the classical current and switching statement; the needed same-graph counting proof is supplied in CA11. The latter checks the nearest-neighbor MMS statement and its dimension-independent scope. No four-dimensional triviality theorem is used. The deeper reflection-positivity input remains the previously approved imported result, not a new proof in this manuscript.

One accidental request reused the known unrelated arXiv identifier 1808.09986. Its returned title again identified a cluster-algebra paper; it supplied no result and was not pursued. A PMC mirror for a different correlation paper returned a browser-verification wall and was not treated as a proof read. Neither failed retrieval enters a premise.

Root supplied a report-level pointer to Ising 3.3.5 batch23, concerning an actual Gaussian-channel cubic variance and a posterior fourth-cumulant budget. Those channel theorems were not adopted in any result here; no proof from that unit is represented as read by this author. The present magnetic tilt is a different, directly defined original-state source.

The companion [exact check](../check/cubic_amplitude.py) and [saved result](../check/cubic_amplitude.json) test the new finite-graph covariance inequalities, including repeated and coincident marked sites. They do not simulate \(\beta_c\), replace the analytic asymptotic argument, or rerun the old force or sign scans. The detailed handoff and final file identities belong in [cubic-amplitude.md](../msg/cubic-amplitude.md).

## 10. Analytic addendum: complex force parameter and Hermite selection

**Author:** cubic_amplitude006. **Added:** 2026-10-09 UTC. **Status:** complete focused addendum, independent review pending. This section is appended after the initial 30,985-byte mathematical freeze, SHA256 `2e2ff8e1d4856ccbc7c17c4a5b7469b51bf8ace472509b826b25f0ad51180aa8`; that entire preceding body is preserved byte-for-byte. No numerical test is added or repeated.

The expansion CA6 extends uniformly to compact sets of \((s,z)\in\mathbb C^2\). This permits rigorous Cauchy differentiation, which selects the first two force Hermite degrees at order \(\alpha_N\). Here Hermite polynomials are tested on the actual \(R_N\); no exact finite-\(N\) Gaussian law or orthogonal Gaussian-chaos decomposition is asserted.

### 10.1 Joint exponential bound and weighted error

The force exponential estimate EM7 says
\(Ee^{tX_N}\le\exp\{t^2\sum_xb_{N,x}^2\}\), for real \(t\), and \(\sum b_{N,x}^2\le1/\kappa\). The spin bound is \(Ee^{tY_N}\le e^{t^2/2}\). Hence Cauchy–Schwarz gives, for any real \(u,v\),
\[
\boxed{
 Ee^{uX_N+vY_N}
 \le\exp\{2u^2/\kappa+v^2\}.}
 \tag{CA51}
\]
The variables need not be independent. Summing over the four sign choices gives
\[
 Ee^{U|X_N|+V|Y_N|}
 \le4\exp\{2U^2/\kappa+V^2\},\qquad U,V\ge0.
 \tag{CA52}
\]
Every fixed polynomial factor in \(|X_N|,|Y_N|\) can be absorbed by increasing \(U,V\). Consequently all such weighted moments are uniformly bounded. For sufficiently large \(N\), \(\lambda_N\le1/2\); CA3 then also bounds every joint exponential moment of \((R_N,Y_N)\) on fixed compact parameter sets.

For \(s,z\in\mathbb C\), set
\[
 U_N(s,z)=isX_N+zY_N,
 \quad \operatorname{Re}U_N(s,z)=-(\operatorname{Im}s)X_N+(\operatorname{Re}z)Y_N.
\]
Using CA51 in Cauchy–Schwarz and then in the same Hölder argument as CA35 proves, uniformly when \(|s|\le S,|z|\le Z\),
\[
 E[(|J_N-1|+|K_N-1|)e^{\operatorname{Re}U_N(s,z)}]
 \le C_{S,Z}N^{-1},
\]
\[
 E[(J_N-1)^2e^{\operatorname{Re}U_N(s,z)}]
 \le C_{S,Z}N^{-3/2}.
 \tag{CA53}
\]
For the second line, explicitly,
\[
 E[(J_N-1)^2e^{uX_N+vY_N}]
 \le(E|J_N-1|^{8/3})^{3/4}
           (Ee^{4uX_N+4vY_N})^{1/4},
\]
and the two factors are bounded by \(CN^{-3/2}\) and \(C_{S,Z}\), respectively. Thus the real-force restriction in Section 6 was not needed for its weighted error estimates.

### 10.2 Endpoint estimate and complex ODE path

At a spin endpoint,
\(\delta_xU_N=isg_x+za_{N,x}\). Along the chord between its endpoints,
\[
 \left|e^{U_N-2\theta\sigma_x\delta_xU_N}\right|
 \le e^{\operatorname{Re}U_N}
       e^{2|\delta_xU_N|},\qquad 0\le\theta\le1.
\]
The coefficient bounds CA28 and \(\sup a_{N,x}\le CN^{-2}\) give a constant depending only on \(S,Z\) for the second exponential. Taylor's integral formula therefore proves
\[
 |\delta_xe^{U_N}-(\delta_xU_N)e^{U_N}|
 \le C_{S,Z}(u_x+|a_{N,x}|)^2e^{\operatorname{Re}U_N},
\]
\[
 |\delta_xe^{U_N}|
 \le C_{S,Z}(u_x+|a_{N,x}|)e^{\operatorname{Re}U_N}.
 \tag{CA54}
\]
Multiplication by the deterministic coefficient sums CA28, or by CA31 for the product-rule term involving \(\delta_xJ_N\), and then expectation using CA51 gives exactly the errors used in CA38–CA40. In particular no uncontrolled modulus \(e^{|\operatorname{Im}s|X_N}\) is discarded.

At each fixed \(N\), all source variables are bounded, so \(F_N(s,z)\), \(A_N(s,z)\), and their derivatives are entire in both variables. Their conditional identities are the same as CA38–CA39, now with a complex derivative in \(s\). Define the exact holomorphic error
\(E_{A,N}(s,z)=\partial_sA_N(s,z)+sA_N(s,z)\). From CA53–CA54,
\[
 \sup_{|s|\le S,\,|z|\le Z}|E_{A,N}(s,z)|
 \le C_{S,Z}(N^{-3/2}+\lambda_N/N).
 \tag{CA55}
\]
Integrate on the straight segment \(u=\theta s\), \(0\le\theta\le1\):
\[
 A_N(s,z)=e^{-s^2/2}C_N(z)
   +\int_0^s e^{(u^2-s^2)/2}E_{A,N}(u,z)\,du.
\]
On this segment, \(|e^{(u^2-s^2)/2}|\le e^{S^2}\) and its length is at most \(S\). Thus the error is bounded by
\(S e^{S^2}C_{S,Z}(N^{-3/2}+\lambda_N/N)\).

For the second differential equation, its integrating factor is
\(e^{s^2/2-iz\lambda_Ns}\). The corresponding propagator along the same segment is bounded in modulus by
\[
 \left|e^{-(s^2-u^2)/2+iz\lambda_N(s-u)}\right|
 \le e^{S^2+2ZS},
\]
using \(\lambda_N\le1\). Hence solving CA38 has the same uniform error as CA42. The expansion of its deterministic integral also remains uniform:
\[
 \int_0^s u\,du=\frac{s^2}{2},\qquad
 \left|\int_0^s u(e^{iz\lambda_N(s-u)}-1)\,du\right|
 \le C_{S,Z}\lambda_N.
\]
The other deterministic exponential has remainder \(O_{S,Z}(\lambda_N^2)\), by \(|e^w-1-w|\le|w|^2e^{|w|}/2\). This proves CA43 on \(\mathbb C^2\).

The residual identity CA44 is algebraic and unchanged. Its shifted arguments obey
\(|s/\mu_N|\le2S\), \(|z-is\lambda_N/\mu_N|\le Z+2S\), for all sufficiently large \(N\). Uniform bounds for the derivatives of \(M_N\) follow from CA52, and
\[
 |C_N'(z)|
 \le\|J_N-1\|_2
           (E[Y_N^2e^{2(\operatorname{Re}z)Y_N}])^{1/2}
 \le C_Z/N.
\]
Thus the Taylor and source-shift estimates in CA44–CA45 apply uniformly on the enlarged compact set. The same division using both sides of CA4 gives
\[
\boxed{
 \sup_{|s|\le S,\,|z|\le Z}
 \left|
 Ee^{isR_N+zY_N}
 -e^{-s^2/2}\left[M_N(z)+is\alpha_N\{zM_N(z)-M_N'(z)\}
                         -\frac{s^2}{2}C_N(z)\right]
 \right|
 \le C_{S,Z}\alpha_NN^{-1/2}.}
 \tag{CA56}
\]
The constant may increase with \(S,Z\), but is independent of the real scale \(N\). This proof uses neither a continuum spin law nor convergence of its moments.

### 10.3 Cauchy differentiation and fixed Hermite degree

Let \(H_k\) denote the probabilists' Hermite polynomial, characterized by
\[
 e^{\zeta r-\zeta^2/2}
 =\sum_{k=0}^{\infty}\frac{\zeta^k}{k!}H_k(r).
\]
Taking \(s=-i\zeta\) in CA56 and multiplying by \(e^{-\zeta^2/2}\) yields
\[
 E[e^{\zeta R_N-\zeta^2/2+zY_N}]
 =M_N(z)+\zeta\alpha_N\{zM_N(z)-M_N'(z)\}
       +\frac{\zeta^2}{2}C_N(z)+\mathscr E_N(\zeta,z),
 \tag{CA57}
\]
where \(\mathscr E_N\) is entire in \((\zeta,z)\) and
\[
 \sup_{|\zeta|\le R,\,|z|\le Z}|\mathscr E_N(\zeta,z)|
 \le C_{R,Z}\alpha_NN^{-1/2}.
 \tag{CA58}
\]
Uniform weighted moments from CA52 justify differentiation of the expectation. More explicitly, for any fixed radii \(\rho,r>0\), Cauchy's formula gives
\[
 |\partial_\zeta^k\mathscr E_N(0,z)|
 \le k!\rho^{-k}C_{\rho,Z}\alpha_NN^{-1/2}
             \quad(|z|\le Z),
\]
\[
 |\partial_\zeta^k\partial_z^\ell\mathscr E_N(0,0)|
 \le k!\ell!\rho^{-k}r^{-\ell}
             C_{\rho,r}\alpha_NN^{-1/2}.
 \tag{CA59}
\]
For source derivatives centered at another \(z_0\), replace the source compact radius in the constant by \(|z_0|+r\). The derivative order and radii are fixed before \(N\) varies.

Consequently, uniformly for \(z\) in compact subsets of \(\mathbb C\),
\[
 \boxed{
 \begin{aligned}
 E[R_Ne^{zY_N}]
   &=\alpha_N\{zM_N(z)-M_N'(z)\}
                          +O_z(\alpha_NN^{-1/2}),\\
 E[(R_N^2-1)e^{zY_N}]
   &=C_N(z)+O_z(\alpha_NN^{-1/2}),\\
 E[H_k(R_N)e^{zY_N}]
   &=O_{k,z}(\alpha_NN^{-1/2}),\qquad k\ge3.
 \end{aligned}}
 \tag{CA60}
\]
The order-zero identity is exactly \(M_N(z)\). In polynomial form, for every fixed nonnegative integer \(\ell\),
\[
 \frac{E[R_NY_N^\ell]}{\alpha_N}
 =\ell EY_N^{\ell-1}-EY_N^{\ell+1}+O_\ell(N^{-1/2}),
 \tag{CA61}
\]
where the first term is zero when \(\ell=0\), and for every fixed \(k\ge3\),
\[
\boxed{\frac{E[H_k(R_N)Y_N^\ell]}{\alpha_N}
                =O_{k,\ell}(N^{-1/2}).}
 \tag{CA62}
\]
The second Hermite degree is instead
\(E[(R_N^2-1)Y_N^\ell]=E[(J_N-1)Y_N^\ell]+O_{\ell}(\alpha_NN^{-1/2})\).

For example, the asymmetry between the two cubic tests is now explicit:
\[
 \frac{E[R_NH_3(Y_N)]}{\alpha_N}
        =D_N+O(\Xi(N)/N^3),\qquad
 \frac{E[H_3(R_N)H_3(Y_N)]}{\alpha_N}=O(N^{-1/2}).
 \tag{CA63}
\]
The first formula uses the sharper CA10; the second follows from CA62 at \(\ell=3,1\). Thus within every fixed family of these Hermite probes, the odd first-order force response is carried by degree one. Higher fixed odd force degrees cannot supply an independent leading amplitude. The even degree-two modulation remains unremoved.

This is a selection statement for the particular original force and common Gaussian spatial profile, at the specified vanishing coupling scale. It does not identify a limiting generator, justify an infinite Hermite-series interchange, prove a static spin limit, or bound \(D_N\) below. The original non-Gaussian conformal-limit problem remains open.
