# A five-spin MTP2 boundary for covariance inversion

**Ising 3.3.3; root author; FM-v1; 2026-10-09 UTC.** This is an exact finite-law comparison. It proves that strict positivity, global spin-flip symmetry and MTP2 do not suffice for an inverse-M covariance once five binary coordinates are allowed. A specified member of the construction violates the zero-field ferromagnetic Ising four-label inequality and therefore is not an actual Ising marginal. No inverse-M counterexample for a pairwise zero-field ferromagnet or for the critical cubic state is asserted. The original scaling-limit problem remains OPEN.

## 1. Question and the small-dimensional input

A positive definite covariance \(C\) has the inverse-M sign property when \((C^{-1})_{ij}\le0\) for every \(i\ne j\). On the binary cube the order is \(-1<+1\). MTP2 means
\[
 p(u\wedge v)p(u\vee v)\ge p(u)p(v)\quad\text{for all }u,v.       \tag{FM1}
\]
This is a property of the probability mass function. The equivalence between MTP2 and an inverse-M covariance for Gaussian distributions does not extend to arbitrary binary laws. Fallat et al., *Total positivity in Markov structures*, Proposition 3.4, Proposition 3.5 and §4.1, provide the relevant closure, positive-support reduction and Gaussian scope [P1].

Foundation's independently sealed IM note already gave the following elementary boundary: every strictly positive, spin-flip invariant MTP2 law on at most four binary spins has an inverse-M covariance. The proof is included here to make the combined dimension statement self-contained. This is an adopted and credited source mechanism, not new root priority. The full IM note remains an author source; this manuscript does not independently review all of its noisy-observation extensions [S1].

For any centered vector \((X,Y,Z)\) with positive definite covariance, let \(P_Z\) denote orthogonal projection onto the linear span of the coordinates of \(Z\), and set \(f=E[X\mid Z]\), \(g=E[Y\mid Z]\). Orthogonality of the conditional noises to functions of \(Z\) gives
\[
 s_{XY}:=E[(X-P_ZX)(Y-P_ZY)]
 =E\operatorname{Cov}(X,Y\mid Z)
  +E[(f-P_Zf)(g-P_Zg)].                                        \tag{FM2}
\]
The first equality defines the off-diagonal entry of the \(2\times2\) Schur complement \(S_C\) of \(C_Z\). Block inversion gives
\[
 (C^{-1})_{XY}=-s_{XY}/\det S_C,\qquad \det S_C>0.               \tag{FM3}
\]
Full support implies positive definiteness because a nonzero linear combination of the spin coordinates cannot vanish on every cube configuration.

To verify the small-dimensional claim, fix a pair \(X,Y\). There are at most two remaining coordinates \(Z\). Spin-flip symmetry makes \(f,g\) odd functions. An odd function of zero, one or two binary variables is, respectively, zero, a multiple of the one variable, or a linear combination of the two variables. Thus the second term of (FM2) vanishes. Each conditional \(2\times2\) table is TP2; its covariance is \(4(p_{++}p_{--}-p_{+-}p_{-+})\ge0\). Hence \(s_{XY}\ge0\) and (FM3) proves the sign for each pair. This proof concerns actual conditional laws, with no Gaussian substitution.

## 2. A strictly positive five-coordinate law

Let \(X,Y,Z_1,Z_2,Z_3\in\{-1,1\}\), and write
\[
 S=Z_1+Z_2+Z_3,\qquad T=Z_1Z_2Z_3,\qquad
 P=Z_1Z_2+Z_1Z_3+Z_2Z_3.
\]
For a real \(J>0\), define the probability law by its actual mass function
\[
 p_J(x,y,z)=\mathcal Z_J^{-1}
 \exp\{J[(x+y)S+P+xT]\}.                                      \tag{FM4}
\]
Here \(xT\) is a four-body interaction. Formula (FM4) is not a pairwise Ising Hamiltonian. Having a higher interaction in a marginal would not, on its own, exclude an Ising representation with hidden spins; the four-point test below supplies that stronger separation for the specified parameter.

All 32 configurations have strictly positive probability. Every monomial in the exponent has even total degree, so simultaneous negation of all five spins leaves the law unchanged. All coordinate means are therefore zero, and its covariance is positive definite.

The law is MTP2 for every \(J>0\). For a fixed pair of coordinates and fixed values of the other three, the conditional log odds ratio equals four times the following effective pair coefficient:

| Pair | Effective coefficient |
| --- | --- |
| \(X,Y\) | \(0\) |
| \(X,Z_i\) | \(J(1+Z_jZ_k)\) |
| \(Y,Z_i\) | \(J\) |
| \(Z_i,Z_j\) | \(J(1+XZ_k)\) |

Indices \(i,j,k\) are distinct wherever they appear. Each entry is nonnegative for every conditioning configuration. Consequently every elementary square of the full-support cube satisfies log supermodularity. Telescoping its coordinate increments gives (FM1) for arbitrary \(u,v\); equivalently this is the positive-support elementary-square criterion [P1]. Some square inequalities are equalities. Strict positivity of the probability law is claimed, not strictness of every MTP2 inequality.

## 3. Exact negative partial covariance

Conditional on \(Z=(Z_1,Z_2,Z_3)\), \(X\) and \(Y\) are independent. Put \(t_k=\tanh(kJ)\). Direct evaluation of the two conditional means gives
\[
 f(Z)=\tanh[J(S+T)]=\frac{t_4}{4}(S+T),
 \qquad
 g(Z)=\tanh(JS)=\frac{t_3+t_1}{4}S+\frac{t_3-3t_1}{4}T.          \tag{FM5}
\]
For aligned \(Z\), \((S,T)=(3,1)\) or \((-3,-1)\). For mixed \(Z\), \(S=\pm1\) and \(T=-S\). These four possibilities check both equalities without a numerical enumeration. In (FM2) the conditional-covariance term is zero. The linear parts in (FM5) are removed by \(P_Z\), leaving
\[
 s_{XY}=\frac{t_4(t_3-3t_1)}{16}
               \|T-P_ZT\|_2^2.                               \tag{FM6}
\]
The residual norm is strictly positive. Indeed \(T\) is not a linear combination of the three coordinate functions on the full cube. For example, comparing the aligned configuration with each configuration having exactly one negative spin forces all three putative coefficients to be 1 and then contradicts the aligned value. Since the marginal on \(Z\) has full support, pointwise nonlinearity also rules out almost-sure equality.

Moreover \(t_4>0\), and the triple-angle identity, with \(t=t_1\in(0,1)\), gives
\[
 t_3-3t_1=\frac{3t+t^3}{1+3t^2}-3t
          =-\frac{8t^3}{1+3t^2}<0.                            \tag{FM7}
\]
Thus \(s_{XY}<0\) and \((C^{-1})_{XY}>0\) for every \(J>0\). No limit in \(J\), singular probability law, sampled statistic or approximate inverse is used.

Combining this construction with §1 gives a sharp dimension boundary for the stated **general class of strictly positive spin-flip invariant binary MTP2 laws**: all such covariances are inverse-M through dimension four, and counterexamples exist in dimension five. This is not a dimension threshold for pairwise Ising models or their marginals, and no literature priority for the classification or example is claimed.

## 4. Closed-form moments and an independent check

Summing \(X,Y\) out of (FM4) gives a \(Z\)-weight proportional to \(e^{JP}\cosh[J(S+T)]\cosh(JS)\). The factor 4 from the two spin sums is common. The two aligned configurations have common weight \(A\); the six mixed configurations have common weight \(B\), where
\[
 A=e^{3J}\cosh(4J)\cosh(3J),\qquad B=e^{-J}\cosh J,\qquad
 \rho=\frac{A}{A+3B}\in(0,1).                                 \tag{FM8}
\]
Thus \(\rho\) is the total probability of the aligned configurations, not the probability of one configuration. Permutation and flip symmetry, together with (FM5), give for distinct \(i,j\)
\[
 s:=E[Z_iZ_j]=\frac{4\rho-1}{3},\qquad
 u:=E[XZ_i]=E[XT]=\rho t_4,
\]
\[
 v:=E[YZ_i]=\rho t_3+\frac{1-\rho}{3}t_1,
 \qquad E[XY]=\rho t_4t_3.                                    \tag{FM9}
\]
For example, on the mixed orbit the mean of \(Z_iZ_j\) is \(-1/3\), the mean of \(SZ_i\) is \(1/3\), and \(f=0\). This explains the factors in (FM9). The \(Z\)-covariance is \((1-s)I+s\mathbf1\mathbf1^{\mathsf T}\), so
\[
 \mathbf1^{\mathsf T}C_Z^{-1}\mathbf1=\frac9{1+8\rho},
 \qquad \|T-P_ZT\|_2^2
 =1-\frac{3s^2}{1+2s}
 =\frac{16\rho(1-\rho)}{1+8\rho}.
\]
Here \(E[TZ_i]=s\). Substituting (FM9) into the Schur complement independently yields
\[
 s_{XY}=E[XY]-uv\,\mathbf1^{\mathsf T}C_Z^{-1}\mathbf1
 =\frac{\rho t_4(1-\rho)(t_3-3t_1)}{1+8\rho}<0,                \tag{FM10}
\]
which agrees with (FM6). Both calculations use the actual two-orbit \(Z\)-law; an independent-spin Gram matrix would give the wrong residual norm.

## 5. An exact Ising-exclusion certificate

For four distinct coordinates define the zero-mean fourth truncated correlation by subtracting all three covariance products. For \(X,Z_1,Z_2,Z_3\), equations (FM9) give
\[
 U_4(X,Z_1,Z_2,Z_3)
 =E[XT]-\sum_{i=1}^3 E[XZ_i]E[Z_jZ_k]
 =\rho t_4(1-3s)=2\rho t_4(1-2\rho),                           \tag{FM11}
\]
where \(j,k\) are the two indices different from \(i\) in each summand. Choose the comparison parameter
\[
 J_\star=\tfrac12\log(4/3)>0.
\]
Then the exact values are
\[
 t_1=\tfrac17,\quad t_3=\tfrac{37}{91},\quad
 t_4=\tfrac{175}{337},\quad t_3-3t_1=-\tfrac2{91},
\]
\[
 \frac AB=e^{4J_\star}\cosh(4J_\star)\frac{\cosh(3J_\star)}{\cosh J_\star}
 =\frac{16}{9}\frac{337}{288}\frac{13}{12}
 =\frac{4381}{1944},\qquad \rho=\frac{4381}{10213}<\frac12.
\]
In particular
\[
 U_4(X,Z_1,Z_2,Z_3)=\frac{6\,602\,050}{104\,305\,369}>0.          \tag{FM12}
\]
The integer simplification uses \(4381=13\cdot337\), \(10213-2\cdot4381=1451\), and \(10213^2=104305369\). These are exact arithmetic identities, not floating-point evidence.

For any finite zero-field pairwise ferromagnetic Ising law, the random-current switching identity gives, at distinct marks,
\[
 U_4(a,b,c,d)=-2G(a,b)G(c,d)
 \mathbb P^{ab,cd}(\mathcal C_a\cap\mathcal C_c\ne\varnothing)
 \le0.                                                       \tag{FM13}
\]
This is the finite ferromagnetic four-label inequality; the current identity is stated in Aizenman–Duminil-Copin, arXiv:1912.07973v4, §3.2, equation (3.11) [P2]. Its application here is dimension independent. No four-dimensional Gaussian scaling result from that paper is used. The inequality is expressed using moments of the four selected coordinates, so it persists under marginalization and under finite-dimensional weak limits on the binary cube. It therefore excludes \(p_{J_\star}\) from every such zero-field ferromagnetic Ising marginal and from limits of such zero-field laws, including actual finite marginals of the free critical cubic state.

Only the specified \(J_\star\) is needed for this exclusion. Formula (FM10) proves the inverse-M failure for the whole \(J>0\) family, but (FM11) changes sign with \(\rho\); no claim of exclusion for every \(J\) is based on this one four-label test. The parameter \(J_\star\) belongs solely to this comparison family and is not the original cubic bare coupling or critical inverse temperature.

## 6. A finite noisy linear-prediction consequence in this comparison class

Let \(W=(Y,Z_1,Z_2,Z_3)\), and predict the positive single-spin target \(X\) by linear least squares. At zero observation noise its coefficient of \(Y\) is
\[
 \beta_Y(0)=-\frac{(C^{-1})_{XY}}{(C^{-1})_{XX}}<0.             \tag{FM14}
\]
For independent standard Gaussian \(N\in\mathbb R^4\), also independent of all five spins, observe \(W+\sqrt hN\), with \(h>0\). The true coefficient vector is
\[
 \beta(h)=(C_W+hI)^{-1}\operatorname{Cov}(W,X).                 \tag{FM15}
\]
Matrix inversion is continuous at the positive definite \(C_W\), so there exists \(h_0(J)>0\) for which \(\beta_Y(h)<0\) whenever \(0<h<h_0(J)\). Equivalently the original independent-noise form \(\sqrt tW+N\) has a negative coefficient at all sufficiently large finite \(t=1/h\), because positive rescaling preserves its sign. This is an existence conclusion from a strict exact inequality; no quantitative threshold for \(h_0\) is asserted.

The underlying spin law remains the actual MTP2 law (FM4), and the noise is independent. MTP2 still makes the nonlinear posterior mean of a positive target nondecreasing in each observation: each fixed Gaussian likelihood only adds real single-site fields, and conditional covariance of increasing spins is nonnegative. The negative linear coefficient thus shows, within this comparison class, that nonlinear posterior monotonicity does not imply coefficientwise positivity of its orthogonal linear projection. It does not produce a negative positive-source coefficient in a genuine Ising marginal, in the original Gaussian spatial source, or at the fixed cubic critical coupling.

## 7. Consequence for the live research route

The reviewed RS route derives a strong positive-omission fourth-moment estimate from the hypothesis that every actual finite covariance has inverse-M. FM shows that this hypothesis cannot be paid using only strict positivity, zero-field spin-flip symmetry and MTP2. The Ising four-label structure rules out the explicit comparison law, so additional Ising information could still prove the needed sign. No converse from all-label Lebowitz to inverse-M is proved here. Neither failure of that argument nor a failure in this larger law class is a counterexample to the RS hypothesis for the critical state.

The free zero-field nearest-neighbor critical cubic law, original full Gaussian source, actual independent observation records, fixed \(R=\lfloor n/16\rfloor\) SQ family and its stated deficit assumption are unchanged in the unit. FM does not use or establish that deficit collapse. It supplies no Binder floor, pure-power normalization, unique all-real-mesh field, non-Gaussian scaling law or Möbius covariance. The finite comparison is useful precisely at its narrower logical scope.

## 8. Sources, authorship and verification scope

- **[S1]** Foundation's *small-marginal-inverse-m-boundary.md*, independently sealed before root's five-variable construction; 116 LF, SHA256 b647f89416f051328fe07663c0eb7ed2b9ff3a8bb726ea59c6ce9e9db24e74ff. The at-most-four argument and general Schur decomposition are adopted from this source and reproduced with credit. Its separate preparation is retained with exact identities. Root read both the main and its 27-LF preparation in full. This is a source adoption, not a complete independent review of IM.
- **[P1]** Fallat, Lauritzen, Sadeghi, Uhler, Wermuth and Zwiernik, *Total positivity in Markov structures*, Annals of Statistics 45(3), 1152–1184 (2017), DOI [10.1214/16-AOS1478](https://doi.org/10.1214/16-AOS1478); [author-hosted PDF](https://web.math.ku.dk/~lauritzen/papers/AOS1478.pdf). Root selected the definition, closure, elementary-square and Gaussian-scope passages; 56 parsed lines in the recorded tool ranges, not a full-paper reading.
- **[P2]** Aizenman and Duminil-Copin, *Marginal triviality of the scaling limits of critical 4D Ising and φ⁴ models*, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), §3.1–3.2 and (3.11). Root selected parsed lines 286–346 in the actual targeted response, including the finite-current convention and four-label sign. This is 61 parsed lines, not a whole-paper intake or an imported four-dimensional limit theorem.

Root supplied and derived (FM4)–(FM12), the explicit positive four-label certificate, and the finite-noise consequence. The derivation uses only analytic two-orbit calculations and finite-dimensional algebra. No numerical enumeration, symbolic program, mathematical test or received helper was executed. Native source copies and source metadata are distinct from newly authored proof. The prospective nonauthor reviewer froze an independent old-source preparation before this candidate was handed over. This author packet contains no review verdict and gives no new vote to any ancestor.
