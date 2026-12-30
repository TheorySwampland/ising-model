# A Gaussian defect controls signed field records

Unit: Ising 3.3.8. Batch 04. Author: Lacia / root.
Research date: 2026-10-08 UTC.

**Scope.** The estimates below concern the prescribed original critical free,
zero-field, nearest-neighbor Ising state, with the original compact-reference
normalizer. They transfer one positive Gaussian probe's fourth defect to
signed characteristic functions, all fixed Schwartz mixed moments, and entire
fixed physical-scale intervals. The comparison field has the actual original
two-point function at every scale and between every pair of scales. It is
not a proposed limiting covariance. No positive defect floor, covariance
uniqueness, fixed pure power, or conformal covariance is proved.

The scalar positive-source Lee--Yang product and the one-test envelope are
credited inputs. The new quantitative use is a signed-source interpolation,
a Gaussian-window error bound, and its physical-path consequences. The
positive four-point scale estimate used below was derived by the FK branch
in this same batch, not by this manuscript.

## 1. State, reference, and one common Gaussian comparator

Use the original reference from [FT](fk-transport-batch-02.md):
a fixed nonnegative compact smooth psi with psi at least one on [0,1]^3,
\[
 X_L(f)=\Gamma_L^{-1}\sum_x f(x/L)\sigma_x,\qquad
 \Gamma_L^2=E\left(\sum_x\psi(x/L)\sigma_x\right)^2,\qquad L\ge2.
 \tag{GD1}
\]
Let G(x-y)=E sigma_x sigma_y. A single centered Gaussian lattice field
(eta_x) with covariance G exists because G is positive semidefinite. Define
\[
 Z_L(f)=\Gamma_L^{-1}\sum_x f(x/L)\eta_x.
 \tag{GD2}
\]
The Gaussian field can be chosen independently of the spins. What matters is
that the **same** eta is used for every L and f. Thus
\[
 E Z_L(f)Z_{L'}(h)=E X_L(f)X_{L'}(h).
 \tag{GD3}
\]
This keeps every cross-scale covariance; independently redrawing a Gaussian
at each physical scale would not satisfy (GD3).

For each fixed L these sums converge absolutely almost surely for fixed
summable coefficients. A tempered version of eta follows, for example, from
E sum_x (1+|x|)^{-5} eta_x^2<infinity. Its polynomially weighted l2 norm is
almost surely finite, so all Schwartz evaluations and their physical-scale
derivatives can be realized simultaneously. The original spin field has
bounded coordinates, so its corresponding convergence is immediate.

Put
\[
 g(u)=e^{-|u|^2},\qquad
 \delta_L=-\kappa_4(X_L(g))>0,\qquad
 \Lambda_L=1+\log(C_*/\delta_L).
 \tag{GD4}
\]
Choose C_* large enough that C_*/delta_L>=e for every L>=2. Existence of this
fixed choice and strict positivity are proved in [RF](retained-joint-flow-batch-04.md),
RF6--RF8: -U4 is nonnegative, its fully repeated origin value is 2, and the
Gaussian source has uniformly bounded variance under the original Gamma.
In particular Var X_L(g) is not set equal to one.

The inherited envelope (FT3--FT9) says, with
p_s(f)=sup_u (1+|u|)^s |f(u)| and s>3,
\[
 E|X_L(f)|^p+E|Z_L(f)|^p\le C_{p,s,\psi}\,p_s(f)^p
 \quad (p\ge1),
 \tag{GD5}
\]
and all fixed normalized source jets have the same kind of bound. For
coefficient arrays or nonsmooth envelopes, the proof uses the sum of
suprema over physical lattice tiles; smoothness is not required for this
estimate. Thus it also applies to positive and negative parts and to cutoffs.

For clarity, the exponential-moment version needed later follows directly
from the already adopted DSS inequality. For a real summable array a and
H=sum_x |a_x| sigma_x, write F=sum_x a_x sigma_x. In a finite free box,
the pressure of F under an arbitrary real tilt has second derivative at most
Var_0 H: bound each tilted covariance in absolute value by the zero-field
two-point function, then sum absolute coefficients. The mean at zero is
zero. Integrating twice gives
\[
 E e^{tF}\le e^{t^2\operatorname{Var}H/2}\quad(t\in\mathbb R).
 \tag{GD6}
\]
The finite-box zero-field comparison is exactly Ding--Song--Sun,
Corollary 1.3, not a Loewner comparison between covariance matrices.
For a fixed summable array, first take the actual critical free-box limit
at finite support, then remove the source truncation by its deterministic
l1 tail. This proves (GD6) in the prescribed state. It also supplies (GD5)
from the native tile variance bound.

## 2. A signed-source transfer with an explicit interpolation proof

We first prove a fixed-source lemma, before any physical scale is sent to
infinity. Let a be real and summable, let h>=|a| be nonnegative and summable,
and write
\[
 F=\sum_x a_x\sigma_x,\qquad H=\sum_x h_x\sigma_x,\qquad
 \varepsilon=-\kappa_4(H)\ge0.
 \tag{GD7}
\]
There is a universal numerical constant C such that
\[
 \boxed{\left|Ee^{itF}
       -e^{-t^2\operatorname{Var}F/2}\right|
       \le C t^4\varepsilon,\qquad t\in\mathbb R.}
 \tag{GD8}
\]
The controlling defect belongs to the positive envelope H. No signed-source
Lee--Yang theorem or sign of kappa4(F) is assumed.

### Positive-source cumulants

For a nonnegative summable source Y, the positive-source Lee--Yang theorem,
boundedness of Y, and paired Hadamard factorization give
\[
 Ee^{zY}=\prod_j(1+z^2/\alpha_j^2),\qquad
 |\kappa_{2n}(Y)|
 =\frac{(2n)!}{n}\sum_j\alpha_j^{-2n}\quad(n\ge2).
 \tag{GD9}
\]
The alpha_j are its positive imaginary zero distances. A zero source is
handled separately. Here all sources are at a fixed lattice scale and are
bounded random variables; there is no unrecorded limiting Gaussian
exponential factor in (GD9).

To recall the passage: the multivariate finite-graph Lee--Yang theorem
applied to fugacities exp(2zw_x), w_x>=0, excludes zeros for Re z nonzero.
With finite source support, the actual free-box limit is compact-uniform
on the complex z plane, by the bounded source. Hurwitz preserves the
zero-free half-planes. Fixed l1 source truncation is again compact-uniform.
An even entire function of exponential type has paired genus-one factors;
pairing cancels their linear exponentials, and evenness removes the
remaining linear factor. The quadratic Gaussian factor of a scaling limit
is not inserted at this fixed-source stage.

In particular,
\[
 |\kappa_{2n}(Y)|
 \le\frac{(2n)!}{n}
 \left(\frac{-\kappa_4(Y)}{12}\right)^{n/2}.
 \tag{GD10}
\]
This is the elementary l^(n/2) versus l1 inequality for the nonnegative
numbers alpha_j^{-4}. The factor 12 equals 4!/2.

### Interpolation to a signed source

Set F_+=sum a_x^+ sigma_x and F_-=sum a_x^- sigma_x.
For d=2n define the real polynomial
\[
 p_d(u)=\kappa_d(F_++uF_-),\qquad \deg p_d\le d.
 \tag{GD11}
\]
For 0<=u<=1 its source is nonnegative and coefficientwise bounded by h.
Entrywise nonnegativity of -U4, including repeated positions, therefore
implies -kappa4(F_++uF_-)<=epsilon. Equation (GD10) bounds p_d on [0,1].

Here is an elementary interpolation estimate, with no complex-source
positivity assumption. At the nodes u_j=j/d, 0<=j<=d, the Lagrange
coefficients evaluated at -1 satisfy
\[
 \sum_{j=0}^d|\ell_j(-1)|
 \le 2^d d^d\sum_{j=0}^d\frac1{j!(d-j)!}
 =\frac{4^d d^d}{d!}\le12^d.
 \tag{GD12}
\]
The first bound uses |(-1)-u_k|<=2 in each numerator; the denominators have
absolute value j!(d-j)!/d^d. The last bound follows from
d!>=(d/e)^d and e<3. Consequently, with B=12,
\[
 \boxed{|\kappa_{2n}(F)|
 \le B^{2n}\frac{(2n)!}{n}
       \left(\frac{\varepsilon}{12}\right)^{n/2},
 \quad n\ge2.}
 \tag{GD13}
\]
Odd cumulants vanish by spin-flip symmetry. This does not assign signs to
the even signed cumulants.

The cumulant power series now converges in the disk
\[
 \xi=B^2|z|^2\sqrt{\varepsilon/12}<1.
\]
Its exponential agrees with the entire mgf near zero, hence throughout the
disk by the identity theorem. In particular it is a genuine analytic
logarithm there, and
\[
 \left|\log Ee^{zF}
       -\tfrac12z^2\operatorname{Var}F\right|
 \le\sum_{n\ge2}\frac{\xi^n}{n}
 \le\frac{\xi^2}{2(1-\xi)}.
 \tag{GD14}
\]
For z=it and xi<=1/2, the remainder is at most xi^2<=1/4.
Since exp(-t^2 Var F/2)<=1, the characteristic-function error is at most
2 xi^2. If xi>1/2, the trivial error bound 2 is at most
(2B^4/3)t^4 epsilon. These two cases prove (GD8), for example with
C=2B^4/3. If epsilon=0, (GD13)--(GD14) follow by the zero-source case or by
continuity; (GD8) is then exact.

The same argument proves an expanding zero-free disk for every signed
source dominated by a positive source with small defect. The statement
comes from interpolation and the cumulant series, not from incorrectly
applying Lee--Yang to a signed ray.

## 3. A common positive envelope controls all mixed moments

Let F_1,...,F_m be summable real spin sources, each coefficientwise dominated
in absolute value by the same h. Suppose Var H<=V_* and use epsilon from
(GD7). For arbitrary real t_i, (GD8) applied to sum_i t_i F_i and envelope
(sum_i |t_i|)h gives
\[
 \boxed{
 \left|E e^{i\sum_i t_iF_i}
 -\exp\left(-\tfrac12\sum_{i,j}t_it_jE F_iF_j\right)\right|
 \le C\left(\sum_i|t_i|\right)^4\varepsilon.}
 \tag{GD15}
\]
Thus the Gaussian comparator uses the full actual covariance matrix.

For every fixed even d>=4 and every list of d sources dominated by h,
cumulant polarization gives
\[
 \operatorname{cum}(F_1,\ldots,F_d)
 =\frac1{d!}\sum_{A\subset\{1,\ldots,d\}}
       (-1)^{d-|A|}
       \kappa_d\left(\sum_{i\in A}F_i\right).
 \tag{GD16}
\]
Each sum on the right is dominated by dh and has envelope defect at most
d^4 epsilon. Hence
\[
 |\operatorname{cum}(F_1,\ldots,F_{2n})|
 \le C_n\varepsilon^{n/2}\quad(n\ge2).
 \tag{GD17}
\]
Formal positions may repeat. This identity is applied to cumulants, not
to moments with physical labels collapsed using sigma_x^2=1.

Let G_1,...,G_m be a centered Gaussian vector with E G_iG_j=E F_iF_j.
The moment-cumulant partition formula has exactly the Wick pairings in
common. For epsilon<=1 every other nonzero partition contains a block of
size at least four; (GD17) bounds its contribution by C epsilon.
The pair blocks are bounded by V_*. If epsilon>1, (GD6) bounds the entire
moment difference uniformly, which is also at most a constant times
epsilon. Therefore
\[
 \boxed{
 \left|E\prod_{i=1}^mF_i-E\prod_{i=1}^mG_i\right|
 \le C_{m,V_*}\varepsilon.}
 \tag{GD18}
\]
Odd products vanish on both sides; for m=1,2,3 the relevant difference is
zero. All constants may depend on the fixed order; no uniform claim in a
growing probe number is made.

## 4. Gaussian-polynomial envelopes retain a power of the defect

Let h_K(u)=(1+|u|^2)^K e^{-|u|^2}, K a fixed nonnegative integer, and suppose
|f_i(u)|<=A_i h_K(u). The original positive four-point measure in RF14--RF16
is
\[
 \nu_L(\boldsymbol x)
 =\frac{[-U_4(\boldsymbol x)]e^{-T}}{-\kappa_4(M_L(g))},
 \qquad T=\sum_{i=1}^4|x_i|^2/L^2.
\]
Its exponential-moment bound and tail integration give
E_(nu_L)(1+T)^j<=C_j Lambda_L^j. Consequently
\[
 \begin{split}
 -\kappa_4(X_L(h_K))
 &=\delta_L E_{\nu_L}
       \prod_{i=1}^4(1+|x_i|^2/L^2)^K\\
 &\le C_K\delta_L\Lambda_L^{4K}.
 \end{split}
 \tag{GD19}
\]
The variance of X_L(h_K) is bounded independently of L by (GD5).

Equations (GD15) and (GD18), with envelope
(max_i A_i)h_K, prove signed joint characteristic and fixed mixed Wick
bounds of order
\[
 O_{\boldsymbol f,m,\boldsymbol t,K}
       (\delta_L\Lambda_L^{4K}).
 \tag{GD20}
\]
For example, if each f_i is a polynomial times this centered Gaussian,
every prescribed physical derivative is another polynomial-Gaussian source
times bounded normalization coefficients from FT7--FT8. Applying (GD18)
to the resulting finite list proves the same type of bound for every
fixed mixed physical derivative of the moment-minus-Wick expression,
with a larger finite logarithmic power. The underlying eta in (GD2) is
unchanged when differentiating, so the derivative of the Wick expression
automatically uses the correct derivative of the cross covariance.

The exponent 4K is convenient, not asserted optimal. No assumed estimate
on any sixth- or higher-order Ursell tensor is used.

## 5. Every real Schwartz probe: a quantitative Gaussian-window estimate

For arbitrary fixed real Schwartz f_1,...,f_m, the following bounds hold
for every fixed integer N>=1:
\[
 \boxed{
 \left|E\prod_iX_L(f_i)-E\prod_i Z_L(f_i)\right|
 \le C_{\boldsymbol f,m,N}\Lambda_L^{-N},}
 \tag{GD21}
\]
and, for all real t_i,
\[
 \boxed{
 \left|Ee^{i\sum_i t_iX_L(f_i)}
       -Ee^{i\sum_i t_iZ_L(f_i)}\right|
 \le C_{\boldsymbol f,N}
      \left(\sum_i|t_i|+\left(\sum_i|t_i|\right)^4\right)
      \Lambda_L^{-N}.}
 \tag{GD22}
\]
The constants are uniform on bounded sets of the required Schwartz
seminorms. They are not asserted uniform over the entire Schwartz space.

**Proof.** Choose a fixed smooth cutoff chi with 0<=chi<=1, equal to one
on the Euclidean unit ball and zero outside the ball of radius two.
For M>=1 set f_i^M(u)=chi(u/M) f_i(u). Use the single positive envelope
h^M(u)=sum_i |f_i(u)|chi(u/M).
Its variance budget is uniform in M and L, because it is bounded by
sum_i |f_i| in the positive two-point form. On its support,
\[
 h^M(u)\le C_{\boldsymbol f} e^{4M^2}g(u),\qquad
 -\kappa_4(X_L(h^M))
 \le C_{\boldsymbol f}e^{16M^2}\delta_L.
 \tag{GD23}
\]
Thus (GD15) and (GD18) control the cutoff source records.

On the complementary tail, (GD5) gives, for every fixed p and N,
\[
 \|X_L(f_i-f_i^M)\|_{L^p}
 +\|Z_L(f_i-f_i^M)\|_{L^p}
 \le C_{\boldsymbol f,p,N}M^{-2N}.
 \tag{GD24}
\]
Indeed its weighted supremum of order s is at most
M^{-2N}p_(s+2N)(f_i), up to a fixed constant. Products are compared by
telescoping and Holder, using the uniform source moments. Characteristic
functions are compared by |e^{iu}-e^{iv}|<=|u-v|.

For large Lambda_L choose
M^2=(Lambda_L-1)/32. Equation (GD23) is then O(sqrt(delta_L)), and
(GD24) is O(Lambda_L^{-N}). The exponential decay of sqrt(delta_L)
absorbs into every fixed inverse power of Lambda_L. If Lambda_L is in a
bounded interval, the uniform moment and characteristic bounds absorb
that range into the constant. This proves (GD21)--(GD22).

This cutoff is only a deterministic estimate of the original observables.
The Ising state, lattice, and Gamma_L have not been changed. The logarithmic
rate reflects allowing Schwartz tails slower than any fixed Gaussian;
domination of every Schwartz function by one Gaussian is false.

## 6. Joint physical-scale record and all fixed response orders

Let I=[a,b] be a fixed compact real interval, f_1,...,f_m fixed real Schwartz
functions, and R large enough that Re^t>=2 for t in an enlarged interval
I+[-1,1]. Use
\[
 Y_R(t)=(X_{Re^t}(f_i))_{i=1}^m,\qquad
 Y_R^G(t)=(Z_{Re^t}(f_i))_{i=1}^m.
 \tag{GD25}
\]
For every fixed jet order J, write these source coefficients at the one
anchor scale R:
\[
 X_{Re^t}(f_i)
 =X_R(f_{i,R,t}),\qquad
 f_{i,R,t}(u)=\frac{\Gamma_R}{\Gamma_{Re^t}}f_i(e^{-t}u).
 \tag{GD26}
\]
The normalization bounds FT6--FT8 give uniformly bounded Gamma ratios on
this fixed interval and uniformly bounded derivatives of those ratios.
Hence f_(i,R,t) and all t derivatives up to any prescribed finite order
range over bounded Schwartz sets, uniformly in R and t.

It follows from (GD21) that for every fixed finite list of times,
every mixed derivative multi-index alpha, and every N,
\[
 \sup_{\boldsymbol t\in I^q}
 \left|\partial_{\boldsymbol t}^{\alpha}
 \left\{E\prod_{\ell=1}^qY_{R,i_\ell}(t_\ell)
       -E\prod_{\ell=1}^qY^G_{R,i_\ell}(t_\ell)\right\}\right|
 \le C_{\alpha,q,N}\Lambda_R^{-N}.
 \tag{GD27}
\]
Derivatives are finite sums of products of the actual source jets. No
derivative of a moving lattice cutoff or grid spacing is taken.

The same inverse-logarithmic rate holds for every fixed time derivative
of the corresponding finite-dimensional characteristic-function
difference, uniformly when its Fourier arguments stay in a fixed compact
set:
\[
 \sup_{\boldsymbol t\in I^q,\,|\boldsymbol u|\le A}
 |\partial_{\boldsymbol t}^{\alpha}
   \{Ee^{i\sum_\ell u_\ell Y_{R,i_\ell}(t_\ell)}
     -Ee^{i\sum_\ell u_\ell Y^G_{R,i_\ell}(t_\ell)}\}|
 \le C_{\alpha,q,N,A}\Lambda_R^{-N}.
 \tag{GD28}
\]
Here is a direct way to justify the response estimate without presuming
a signed complex Lee--Yang theorem. GD22 bounds the undifferentiated
difference by every inverse logarithmic power on the enlarged interval.
All its derivatives through any fixed order are uniformly bounded by
the source-jet moments in GD5. For a derivative of total order j, the
mixed forward difference on a step h equals h^j times that derivative,
up to O(h^{j+1}) times a uniform derivative bound. Its absolute value is
at most 2^j times the supremum norm of the original function. Choosing
h of order epsilon^(1/(j+1)) bounds the derivative by C epsilon^(1/(j+1)).
Start GD22 with an arbitrarily larger inverse logarithmic power to
obtain GD28. The enlarged interval pays the forward steps at its boundary.

In particular, if R_n->infinity and delta_(R_n)->0, the two path laws become
indistinguishable weakly in C^K(I;R^m), for every fixed K:
\[
 d_{\rm BL}\bigl(\operatorname{Law}Y_{R_n},
                 \operatorname{Law}Y^G_{R_n}\bigr)\longrightarrow0.
 \tag{GD29}
\]
This convergence has no claimed inverse-logarithmic rate in the full
path metric. To prove it, the uniform bounds on the H^(K+2)(I) second
moments give tightness in C^K by compact Sobolev embedding. The Gaussian
paths have exactly the same second-moment bounds by GD3. Every subsequence
of paired laws has a further weakly convergent pair. GD22, or GD28 for
jet evaluations, identifies all finite-dimensional evaluation laws of
the two limits. A countable dense set of time/jet evaluations determines
the Borel law on C^K, so those limits coincide. This proves GD29 by
contradiction and tightness, even when neither family has a unique limit.

Every path-law subsequential limit on such a branch is Gaussian. The
comparator consists of one Gaussian lattice field evaluated on the
entire physical path; its weak limits in C^K are Gaussian. This statement
does not make the path covariance stationary in log scale or choose it
uniquely.

## 7. Whole tempered-field consequence, and its precise logical limit

If L_n->infinity and delta_(L_n)->0, every strong-S' law subsequential
limit of X_(L_n) is a centered Gaussian random tempered distribution.
All its fixed Schwartz moments are the corresponding Wick moments.
This follows from GD21--GD22 and the established one-test tightness.
One can see the topology explicitly as follows.

Let A=1-Delta_u+|u|^2 be the positive harmonic-oscillator operator. For
an integer m large enough, p_s(f)<=C||A^m f||_2. Choose n>m+3/2.
In the Hermite eigenbasis, the embedding H_n->H_m is Hilbert--Schmidt:
the oscillator eigenvalue multiplicity at order k is O(k^2), and
sum_k k^(2-2(n-m))<infinity. Thus GD5 implies uniform second moments
of X_L and Z_L in H_(-n). Balls of H_(-n) are compact in H_(-n-1),
and its inclusion into S' with the strong topology is continuous.
This supplies common compact tightness sets. On any resulting limit,
every real Schwartz evaluation has the Gaussian characteristic function
identified by GD22 after the covariance subsequence is taken. The
uniform moments from GD5 justify all fixed moment passages.

The covariance subsequence is still needed. GD22 compares the original
law to its **current** Gaussian covariance, which may move with L.
Neither this theorem nor RF's physical-scale comparison proves that
delta_L has a positive floor or tends to zero. If there is a Gaussianizing
branch, the Gaussian character is shared by all its fixed-ratio
physical-scale records; it does not thereby solve the original
non-Gaussian target.

Likewise a nonzero defect does not specify higher Lee--Yang coordinates.
The fixed pure-power amplitude and full-sequence covariance/shape
selection remain separate obligations.

## 8. Failure record and verification

The envelope in GD7 is essential. For a two-spin zero-field ferromagnet
with G_ab=1/3, the signed source F=sigma_a-sigma_b has
\[
 EF^2=4/3,\qquad EF^4=16/3,\qquad
 \kappa_4(F)=0,\qquad \kappa_6(F)=-128/9.
 \tag{GD30}
\]
Its three-point-support law is non-Gaussian. The positive envelope
H=sigma_a+sigma_b instead has -kappa4(H)=32/3.
Thus replacing epsilon by -kappa4(F) would already make GD8 false in a
finite homogeneous pair ferromagnet. This comparison graph is not the
prescribed critical cubic state.

Further excluded inferences are: a Gaussian envelope for every Schwartz
tail; independent Gaussian redraws at different physical scales;
inference of covariance convergence from a vanishing fourth defect; and
an assumption that higher even cumulant tensors have a signed PSD
extension. The proof uses only scalar positive-source Lee--Yang and
polynomial interpolation, so it does not conflict with the native
signed sixth-tensor obstruction in batch01.

A targeted exact checker is provided separately. It checks the new
interpolation identity against direct finite-source cumulants, the
factorial interpolation budget, the mixed polarization identity, and
GD30. It does not fit a critical exponent, approximate the original
critical state, or certify any asymptotic rate by finite enumeration.
No older search or checker is rerun for this manuscript.

## 9. Source and proof dependency

- [FT](fk-transport-batch-02.md), FT1--FT9, at research commit
  8287b80d569abdc5c8e96ca447ab16b9e67cff19: original compact reference,
  exact lattice tile envelope, and all fixed real-scale source jets.
  The used section was read again for the present application.
- [RF](retained-joint-flow-batch-04.md), RF1--RF18, initial frozen SHA256
  34dff8a5a753d019c55431fd6dc9ecb555582bdcf1bd956ff6008d143b591d89:
  positive four-point measure, the unchanged normalizer, and its
  logarithmic moment budget. Its main proof and its reference
  normalization were inspected directly; RF has its own separate
  nonauthor review. GD's signed interpolation is not part of RF.
- Unit 3.3.2, [Lee--Yang coordinates](https://github.com/TheorySwampland/ising-model/blob/3a3508a4335e81173eb42b3517cce6b2e4fddad2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/lee-yang-coordinates.md),
  read completely at the batch04 intake: the scalar paired product,
  its Gaussian-limit caveat, and the positive-cone polarization
  distinction. Its new low-root response hypotheses are not adopted.
- Srivastava--Szegedy, [arXiv:1407.5991v1](https://arxiv.org/html/1407.5991v1),
  Theorem 2: the primary finite-graph zero-free fugacity region was
  reread directly, including its strict-coordinate and connected-graph
  conditions. In the original finite free boxes the edge activity is
  exp(-2 beta_c) in (0,1). The fixed nonnegative source has at least one
  nonzero coefficient. Disconnected zero-source components are harmless
  positive constants. The fixed-source critical passage is written in
  Section 2; no zero-velocity theorem is required.
- Ding--Song--Sun, [arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3),
  Corollary 1.3: the primary finite-graph arbitrary-real-field statement
  was reread directly. Only its covariance bound and the explicit
  fixed-source limiting argument in Section 1 are used.

The complete ENTRY.md, input/problem.md and input/README.md were reread
at batch start. No other unit is changed. This is a quantitative
original-model transfer and a conditional characterization of a
Gaussianizing branch, not a proof that such a branch exists or a
resolution of the full problem.
