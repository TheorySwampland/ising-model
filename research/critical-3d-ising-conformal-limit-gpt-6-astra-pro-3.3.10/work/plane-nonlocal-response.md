# The actual covariance metric for nonlocal plane quadratics

**Unit:** Ising 3.3.10. **Batch:** 19, 2026-10-12 UTC.  
**Author:** Lacia / `/root/nonlocal_plane`.  
**Status:** accepted [complete independent noncontributor review](../msg/batch19-nonlocal-plane-review.md), with full author readback.
Only this status paragraph changed after the reviewed freeze; the original problem remains open.  
**Read baseline:** remote main
`19160e9dede421565ba20ad4490b228bbfda5ea0`; unchanged owned baseline
`a1652b10811853f33f8edecee321b1136deec823`.

## 0. Result and the change from QR

An arbitrary finite quadratic plane observable has an ordinary variance
lower bound which retains the **actual plane two-point covariance**.
It is uniform in the observable's range, support, degree as a pair graph,
and coefficient signs. If A is its symmetric zero-diagonal coefficient
matrix and G is the actual spin two-point matrix on its endpoints, then

\[
 \boxed{\qquad
 \operatorname{Var}_\mu\!\left(\frac12\sigma^T A\sigma\right)
       \ge \frac{v_\beta}{4}\operatorname{tr}(A G A),
 \qquad v_\beta=\operatorname{sech}^2(6\beta)>0.
 \qquad}
 \tag{NP1}
\]

This is a true positive-semidefinite comparison for the **ordinary**
pair covariance Gram. Its right side is a one-particle covariance sum
form, not a Gaussian quadratic covariance product. The proof never
asserts that the four-point deficit is positive semidefinite.

QR controlled the Euclidean norm of all aggregated pair coefficients.
NP1 also detects coherent rows of coefficients: for the complete pair
sum on n plane sites, its variance lower bound contains the actual plane
susceptibility, giving a factor of that susceptibility beyond the
coefficient-square estimate. The complete signed coefficient class is
retained in this statement; entrywise positivity is not used to remove
signs from a quadratic form.

The new mechanism is a two-color conditional derivative estimate. Within
either physical plane checkerboard class, conditioning on **all other
three-dimensional spins** gives an independent spin law. Its exact
centered product expansion bounds the full conditional derivative energy
by the polynomial degree times its conditional variance. Averaging the
two valid variance bounds proves NP1 and a more general finite-degree
estimate below. No range-dependent block coloring is needed.

The resulting quadratic-projection bound uses an explicit inverse
covariance-sum metric. The zero-diagonal constraint is retained, including
an exact Schur correction. It supplies a sharper actual-model condition
under which **all** dense quadratic responses would vanish, but it does
not prove that condition or supply a nonzero response. The generic
ordinary-projection interpretation was already made by peer PV; that
Hilbert-space identity is not claimed as a new result here.

## 1. Model, derivatives, and the finite-degree estimate

For Sections 1--3, let mu be any Gibbs state for the same zero-field
nearest-neighbor interaction on `Z^3` at a fixed finite `beta>=0`.
Translation invariance, extremality, spin-flip symmetry, and reflection
positivity are not required in those sections. Set

\[
 P=\{0\}\times\mathbb Z^2,
 \qquad P_c=\{(0,i_2,i_3):i_2+i_3=c\pmod2\},\quad c=0,1.
 \tag{NP2}
\]

Let S be a finite subset of P. Write every real function under discussion
as its aggregated squarefree spin polynomial. Assume its total spin
degree is at most d, where `d>=1` is finite, and define

\[
 W(\sigma)=\sum_{A\subset S,\,|A|\le d}\alpha_A\sigma_A,
 \qquad
 D_i W=\frac{W(\sigma^{i,+})-W(\sigma^{i,-})}{2}
       =\sum_{A\ni i}\alpha_A\sigma_{A\setminus\{i\}}.
 \tag{NP3}
\]

The derivative is independent of `sigma_i`. Coefficients, degrees and
support may vary between different observables. This section puts no
geometric range bound on the sets A. Constants have zero derivatives.

**Theorem NP-A.** In the stated Gibbs law,

\[
 \boxed{\qquad
 \operatorname{Var}_\mu W
       \ge \frac{v_\beta}{2d}
               \sum_{i\in S}E_\mu[(D_i W)^2].
 \qquad}
 \tag{NP4}
\]

The expected squared derivatives are under the actual interacting law.
They are not replaced by counting-measure coefficient norms. This
distinction matters for a mixed polynomial with nonlocal counterterms.

### Proof by the actual conditional product law

Fix one color and let `I=S intersect P_c`. Condition on
`mathcal F_I=sigma(sigma_x:x in Z^3 without I)`. There is no physical NN
edge between two vertices of I. The finite DLR law is therefore

\[
 \prod_{i\in I}\frac{e^{h_i s_i}}{2\cosh h_i},
 \qquad |h_i|\le6\beta,
 \qquad m_i=\tanh h_i,
 \qquad v_i=1-m_i^2\ge v_\beta.
 \tag{NP5}
\]

In particular both normal-direction neighbors are part of the conditioned
exterior. This does not assume that the unconditioned plane marginal is
a two-dimensional NN Gibbs measure.

For each such exterior configuration, expand W in the independent
centered variables `xi_i=sigma_i-m_i`:

\[
 W=\sum_{A\subset I,\,|A|\le d}c_A\prod_{i\in A}\xi_i.
 \tag{NP6}
\]

The c_A may depend on the exterior. Centering individual coordinates
does not increase the total degree. Distinct centered products in NP6
are orthogonal, with squared norm `prod_(i in A) v_i`. Hence

\[
 \begin{split}
 \operatorname{Var}(W\mid\mathcal F_I)
    &=\sum_{\varnothing\ne A\subset I}c_A^2\prod_{i\in A}v_i,\\
 E[(D_i W)^2\mid\mathcal F_I]
    &=\sum_{A\ni i}c_A^2\prod_{j\in A\setminus\{i\}}v_j,\\
 \sum_{i\in I}v_i E[(D_i W)^2\mid\mathcal F_I]
    &=\sum_{\varnothing\ne A\subset I}|A|c_A^2\prod_{i\in A}v_i
      \le d\operatorname{Var}(W\mid\mathcal F_I).
 \end{split}
 \tag{NP7}
\]

For the derivative identity, `D_i xi_i=1` and every m_j is measurable
with respect to the same exterior. Thus differentiating NP6 gives the
original derivative NP3. Terms sharing endpoints cause no problem:
orthogonality is for the complete centered subsets, not an assumed
independence of all pair products.

Use `v_i>=v_beta`, take expectation, and use total variance. For each of
the two colors separately this gives

\[
 \operatorname{Var}_\mu W
      \ge\frac{v_\beta}{d}
              \sum_{i\in S\cap P_c}E_\mu[(D_i W)^2].
 \tag{NP8}
\]

Add these two inequalities and divide by two. The result is NP4. The
same full variance appears on both left sides: this proof does not add
variances of separate spin degrees or of the two restrictions of W.
All selected sets are finite, even when S will later grow with the mesh.
No infinite-half-space uniqueness or conditional-product theorem enters.
QED.

### Linear and highest-degree consequences

For every real linear combination `L=sum_i t_i sigma_i`, NP4 with d=1
gives

\[
 \operatorname{Var}_\mu L\ge\frac{v_\beta}{2}\sum_i t_i^2.
 \tag{NP9}
\]

Also, for every polynomial of total degree at most d,

\[
 \operatorname{Var}_\mu W
    \ge \left(\frac{v_\beta}{2}\right)^d
                         \sum_{|A|=d}\alpha_A^2.
 \tag{NP10}
\]

To prove NP10 by induction, use NP9 for d=1. For `d>=2`, NP4 bounds
the variance below by `(v_beta/(2d)) sum_i Var(D_i W)`, since the second
moment bounds the variance. Apply the induction statement at degree
`d-1` to each derivative. Each coefficient indexed by an original set
A of size d is counted exactly d times, once for each `i in A`.
The factor d cancels the denominator. This proves NP10, including
arbitrary lower-degree terms in the same W.

NP10 controls only the highest chosen degree. No sum of all coefficient
squares is claimed for an unrestricted mixed nonlocal polynomial.
PL's simultaneous local coefficient theorem has a different scope and
is not replaced by this consequence.

## 2. The actual pair Gram retains the full row covariance

Let E be any finite collection of distinct unordered pairs of different
plane vertices, with endpoint set S. Aggregate duplicate pairs and remove
diagonal products as constants. Define

\[
 \begin{split}
 W_\alpha&=\sum_{e=\{i,j\}\in E}\alpha_e\sigma_i\sigma_j
           =\tfrac12\sigma^T A_\alpha\sigma,\\
 (A_\alpha)_{ij}&=(A_\alpha)_{ji}=\alpha_{\{i,j\}}
                    \quad(\{i,j\}\in E),\\
 (A_\alpha)_{ii}&=0,
 \qquad (A_\alpha)_{ij}=0\quad(\{i,j\}\notin E),\\
 G_S(i,j)&=E_\mu[\sigma_i\sigma_j].
 \end{split}
 \tag{NP11}
\]

The matrix G_S is the raw second-moment matrix. In the prescribed
critical spin-flip symmetric state it is also the covariance matrix.
In every state allowed here it satisfies `G_S >= (v_beta/2) I`, because
its quadratic form is `E L^2>=Var L` and NP9 applies. In particular it
is strictly positive definite.

The exact derivative of W is
`D_i W_alpha=sum_j (A_alpha)_(ij) sigma_j`. Therefore NP4 at d=2 gives

\[
 \operatorname{Var}_\mu W_\alpha
   \ge\frac{v_\beta}{4}\sum_i
                E_\mu\left(\sum_j(A_\alpha)_{ij}\sigma_j\right)^2
   =\frac{v_\beta}{4}\operatorname{tr}(A_\alpha G_S A_\alpha).
 \tag{NP12}
\]

This proves NP1. It includes all NN pairs and all other pair ranges in
the same proof. Nothing resembling an induced matching in the observable
pair graph is required. Adding a deterministic constant leaves NP12
unchanged.

To express its operator content, let

\[
 \Gamma_E(e,f)
   =\operatorname{Cov}_\mu(\sigma_{e_-}\sigma_{e_+},
                           \sigma_{f_-}\sigma_{f_+}),
 \qquad
 \alpha^T H_E\alpha=\operatorname{tr}(A_\alpha G_S A_\alpha).
 \tag{NP13}
\]

The derivative Gram H_E has the explicit entries

\[
 H_E(e,f)=
 \begin{cases}
  2,&e=f,\\
  G_S(j,k),&e=\{i,j\},\ f=\{i,k\},\ j\ne k,\\
  0,&e\cap f=\varnothing.
 \end{cases}
 \tag{NP14}
\]

Indeed, a single pair contributes in both endpoint derivatives. Two
different pairs contribute a cross term only in their common endpoint
derivative, if they have one. Expanding the sum of derivative second
moments gives exactly NP14, including its factors.

Since NP12 holds for every real signed alpha, it is the genuine
positive-semidefinite comparison

\[
 \boxed{\quad
 \Gamma_E\succeq\frac{v_\beta}{4}H_E,
 \qquad H_E\succeq v_\beta I,
 \qquad\Gamma_E\succeq\frac{v_\beta^2}{4}I.
 \quad}
 \tag{NP15}
\]

For the second inequality use `G_S >= (v_beta/2)I` and
`tr(A_alpha^2)=2 sum_e alpha_e^2`. The final Euclidean lower bound is
a corollary; the full H_E is the stronger information retained below.
These constants improve QR's Euclidean constant, but no old QR proof or
statement is being altered.

## 3. A dense observable detects the improvement

Take the complete pair collection on any finite S with `n=|S|>=2`, and
put `M_S=sum_(i in S) sigma_i`. For its coefficient vector alpha=1,

\[
 W=\frac12(M_S^2-n),\qquad A=\mathbf1\mathbf1^T-I,
 \qquad V_S=E_\mu M_S^2,\qquad\chi_S=V_S/n.
 \tag{NP16}
\]

Here chi_S is an actual averaged plane susceptibility, with no proposed
critical exponent inserted. The exact identity
`A^2=(n-2) 1 1^T+I` gives

\[
 \boxed{\quad
 \operatorname{Var}_\mu W
       \ge\frac{v_\beta}{4}\big[(n-2)V_S+n\big],
 \qquad
 \operatorname{Var}_\mu(M_S^2)
       \ge v_\beta\big[(n-2)V_S+n\big].
 \quad}
 \tag{NP17}
\]

The pure coefficient-square lower bound is of order n squared. When
chi_S grows, NP17 retains a factor of order chi_S beyond that bound.
This comparison is an identity and inequality in the original finite
spin marginal, not an assertion that chi_S has any chosen growth law.

For example return to the critical free state and the literal cylinder
`B_UV=(U-theta U)(V-theta V)/2` of PL. If

\[
 F_U(i)=\sum_x|u_x|G(x,i),\qquad
 F_V(i)=\sum_y|v_y|G(y,i),
\]

PL19 at a plane pair gives the unchanged valid estimate

\[
 |\operatorname{Cov}(B_{UV},\sigma_i\sigma_j)|
    \le F_U(i)F_V(j)+F_U(j)F_V(i).
 \tag{NP18}
\]

In particular, for `F_U<=f_*` and `F_V<=g_*` on S, NP17 yields

\[
 \frac{|\operatorname{Cov}(B_{UV},W)|}{\sqrt{\operatorname{Var}W}}
 \le \frac{2 f_*g_* n(n-1)}
            {\sqrt{v_\beta}\sqrt{(n-2)V_S+n}}.
 \tag{NP19}
\]

The sampled M0 premise, original normalization b_a and separated bulk
sources in PL21--22 give `f_*g_*<=C M^2 q_a^2`, with
`q_a=a^3/|b_a|`, at the same original mesh. On a fixed physical patch
with n sites, the right side of NP19 is of order
`M^2 q_a^2 n/sqrt(chi_S)` when n grows, in place of the coefficient-only
order `M^2 q_a^2 n`. All range and density restrictions have been removed
from this particular dense comparison.

This is an improved upper control, not a positive response theorem.
Neither NP17 nor NP19 forces the normalized response to vanish at a
macroscopic dense support under M0 and the target power alone. They do
not supply a lower bound on its numerator. The main unrestricted signed
response condition is the exact metric condition in the next section.

## 4. The actual signed variational response

At this section's fixed finite S, let Z be any real square-integrable
random variable on the original spin probability space. It need not be
plane measurable. Center it without changing the following covariances.
Set

\[
 r_e=\operatorname{Cov}_\mu(Z,\sigma_{e_-}\sigma_{e_+}),
 \qquad
 R_{ij}=R_{ji}=r_{\{i,j\}}\ (\{i,j\}\in E),
 \quad R_{ii}=0,
\]

and set the other entries of R to zero. Let `mathcal Q_E` be the
ordinary `L^2_0(mu)` span of these centered pair monomials, and let
Pi_E be its orthogonal projection. NP15 makes Gamma_E invertible when
E is nonempty. The exact variational identity is

\[
 \begin{split}
 \mathcal R_E(Z)^2
 &:=\sup_{\alpha\ne0}
       \frac{\operatorname{Cov}_\mu(Z,W_\alpha)^2}
            {\operatorname{Var}_\mu W_\alpha}
   =r^T\Gamma_E^{-1}r
   =\|\Pi_E(Z-EZ)\|_2^2,\\
 \mathcal R_E(Z)^2
 &\le\min\left\{\operatorname{Var}_\mu Z,
                       \frac4{v_\beta}r^T H_E^{-1}r\right\}.
 \end{split}
 \tag{NP20}
\]

If r=0 all terms are zero. Otherwise the exact supremum is attained by
any nonzero scalar multiple of `Gamma_E^(-1) r`: substitute
`Gamma_E^(1/2) alpha` and use Euclidean Cauchy--Schwarz. The same vector
gives the orthogonal projection coefficients by its normal equations.
For the second line, apply NP15 in the denominator before maximizing;
equivalently, invert the genuine positive-semidefinite comparison.
For an empty pair collection every quantity is defined to be zero.

No entrywise attachment bound has been passed through an inverse matrix
in NP20. Its r is the **actual signed response vector**. Entrywise GKS
or PL18--19 by themselves do not bound this inverse metric by a product
of entrywise majorants.

### The covariance-sum operator with the actual pair restriction

Use the real symmetric matrix space on S with Frobenius inner product.
Let `mathcal A_E` be its subspace of matrices supported on the allowed
off-diagonal pairs, and let P_E denote its orthogonal projection. Define

\[
 \mathcal T_G(A)=\frac12(G_S A+A G_S),
 \qquad
 T_E=P_E\mathcal T_G\big|_{\mathcal A_E}.
 \tag{NP21}
\]

This is a strictly positive self-adjoint operator on the **actual**
coefficient space. Indeed
`<A,T_E A>_F=tr(A G_S A)>=(v_beta/2)||A||_F^2` there. Also
`Cov(Z,W_alpha)=<R,A_alpha>_F/2`. Maximizing this form proves the exact
conversion

\[
 r^T H_E^{-1}r=\frac14\langle R,T_E^{-1}R\rangle_F.
\]

Thus the new usable criterion is

\[
 \boxed{\qquad
 \mathcal R_E(Z)^2
     \le \frac1{v_\beta}\langle R,T_E^{-1}R\rangle_F.
 \qquad}
 \tag{NP22}
\]

It applies to any finite mesh-dependent collection E, including all
macroscopically separated pairs on a dense plane patch. If its right
side tends to zero on the original mesh set, every variance-normalized
quadratic response on that same collection tends to zero. A response
bounded below by epsilon would necessarily force
`<R,T_E^(-1)R>_F >= v_beta epsilon^2`. A nonzero lower bound on this
last expression alone is **not sufficient** for a positive actual
response, since NP15 supplies only one side of the Gram comparison.

The actual gap has therefore become a covector estimate in a specified
metric. No two-point estimate alone manufactures R, and the source
attachments in NP18 do not prove the required signed inverse-metric
bound. Taking only the smallest eigenvalue of G_S would discard the
improvement; that reduction is not used in NP22.

## 5. Explicit inverse sum and the diagonal Schur correction

Here take E to be the complete distinct-pair collection on S, so that
`mathcal A_E=Sym_0(S)`, the symmetric zero-diagonal matrices. Denote T_E
by T_0. First consider the larger auxiliary symmetric matrix space,
solely to compute its positive operator `mathcal T_G`. If
`G_S=O diag(lambda_1,...,lambda_n) O^T` and `Rhat=O^T R O`, then

\[
 \begin{split}
 (O^T\mathcal T_G^{-1}(R)O)_{kl}
      &=\frac{2\widehat R_{kl}}{\lambda_k+\lambda_l},\\
 \langle R,\mathcal T_G^{-1}R\rangle_F
      &=\sum_{k,l=1}^n\frac{2|\widehat R_{kl}|^2}
                                     {\lambda_k+\lambda_l}.
 \end{split}
 \tag{NP23}
\]

All lambdas are positive by NP9. The denominators are sums of two
actual one-particle eigenvalues. They are not their products, as would
appear in a Gaussian quadratic covariance.

There is a precise correction to NP23 for the forbidden diagonal
coefficients. Let D embed a real vector as a diagonal matrix, so
`D^*A=diag(A)`, and put

\[
 Q=D^*\mathcal T_G^{-1}D,
 \qquad b=D^*\mathcal T_G^{-1}R.
 \tag{NP24}
\]

Q is positive definite because D is injective and `mathcal T_G^(-1)`
is strictly positive. Then the exact distinct-pair inverse metric is

\[
 \boxed{\quad
 \langle R,T_0^{-1}R\rangle_F
  =\langle R,\mathcal T_G^{-1}R\rangle_F-b^TQ^{-1}b
  \le\sum_{k,l}\frac{2|\widehat R_{kl}|^2}{\lambda_k+\lambda_l}.
 \quad}
 \tag{NP25}
\]

To prove the equality, set
`A_*=mathcal T_G^(-1)(R-D Q^(-1)b)`. NP24 gives `D^*A_*=0`, and
applying the zero-diagonal projection to `mathcal T_G A_*` gives R.
Hence `A_*=T_0^(-1)R`. Pairing with R and using self-adjointness yields
NP25. The subtracted term is nonnegative. This is ordinary finite
linear algebra after the proved variance comparison, with no Ising
law altered by the auxiliary matrix space.

For two sites, write

\[
 G_S=\begin{pmatrix}1&g\\g&1\end{pmatrix},
 \qquad R=\begin{pmatrix}0&r\\r&0\end{pmatrix}.
\]

The actual T_0 is the identity on its one-dimensional matrix subspace,
so `<R,T_0^(-1)R>_F=2r^2`. In contrast, NP23 is
`2r^2/(1-g^2)`; the correction in NP25 is exactly
`2g^2r^2/(1-g^2)`. Thus retaining the actual zero-diagonal restriction
can materially change this metric even in the smallest pair space.
The two-site correlation g here is the actual marginal correlation;
its strict `|g|<1` already follows from NP9. This calculation is an
exact normalization check, not a simulation or a new critical-model
counterexample.

For a restricted pair collection E, the compression T_E in NP21 is
the exact object. Dropping additional support constraints can only
increase its variational upper bound. Formula NP25 is asserted for the
complete pair collection; absent edges are not silently restored in an
assertion of equality for a smaller collection.

## 6. Plane prediction, the OS distinction, and the remaining target

For `Z=B_UV-E B_UV` in the critical free state, define only the literal
full-plane predictor
`v=E[Z|sigma(sigma_i:i in P)]`. This conditional expectation exists
because the source cylinder is square integrable. Since every element
of the finite quadratic space is plane measurable,

\[
 \Pi_E v=\Pi_E Z,\qquad
 \inf_{W\in\mathcal Q_E}\|v-W\|_2^2
       =\|v\|_2^2-\mathcal R_E(Z)^2.
 \tag{NP26}
\]

This generic projection interpretation is already explicit in peer
PV14--17 for its local mixed-degree space. Its use here concerns the
arbitrary-range quadratic space and the new actual Gram metric NP22.
The full-plane conditional-covariance interpretation from CC14--16
is not needed for NP26 or for any proof above. Adopting that further
interpretation would retain CC's separate conditional-product premise.

NP22 bounds only this finite quadratic projection. It neither bounds
the whole norm of v nor proves that v admits a uniformly accurate
quadratic approximation on a fixed physical patch. Exhausting a finite
pair collection at each fixed mesh is not a uniform approximation
theorem as that mesh tends to zero. Nonlinear predictors of increasing
spin degree remain outside the quadratic supremum.

The matrices Gamma_E and H_E use ordinary Ising covariance. They are
not the separated-cap reflection Gram in GG and GT. The conditional
variance argument in NP7 cannot be used to obtain a positive lower
bound on a bulk OS norm. An auxiliary Gaussian field, a reflected
diagonal mode, and a plane-prediction isometry for arbitrary bulk states
were not used. Neither the actual retained signed stress vector nor its
source derivatives receive a bound from NP22.

The new useful input is therefore an actual range-free Gram floor and
its susceptibility-sensitive signed dual. The remaining plane route
requires either a nonzero actual response of the correct scale, or an
estimate on R in NP22 together with any approximation needed for the
larger predictor. The original non-Gaussian amplitude, fixed power
normalization, full real-mesh law and mixed-moment convergence,
clustering, smooth separated kernels, and finite-image conformal
covariance have not been proved or refuted.

## 7. Source identity, overlap, and formation

The repository guide and the complete original owned problem were read.
No shared path, peer unit, or earlier owned proof was modified.
`AGENTS2.md` was not read. All computations above are analytical.
Python was used only through `uv run --no-project` for exact source
identity checks, with no enumeration, simulation, or old checker rerun.

The complete operative manuscripts were read at the following fixed
identities; an initially truncated combined display was recovered by
separate full or overlapping reads before the scopes below were set.

| Source | Actual read and adopted scope | Git blob |
|---|---|---|
| Owned [QR](plane-pair-coercivity.md) | Full 449 LF; complete prior variance proof, ordinary norm and coefficient quantifiers; comparison of contribution only, not a premise of NP4 | `a9567a4a5df502e379255cda5002241024ddaebe` |
| Owned [PL](plane-local-polynomial-response.md) | Full 527 LF; actual finite DLR scope and simultaneous mixed-polynomial comparison; PL19 and PL21--22 supply the displayed response example | `4cb8d1d89e65e82b48406d5a9f982c8592dd6166` |
| Owned [GG](gaussian-gram-response.md) | Full 626 LF; exact distinction between ordinary and reflected Gram, unordered-pair compression, and failure of inferring Loewner order from entrywise signs | `c76f36b4690670c1ac5b336ea7e867b38ff65cb5` |
| Peer [CC](https://github.com/TheorySwampland/ising-model/blob/19160e9dede421565ba20ad4490b228bbfda5ea0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/conditional-cumulant.md) | Complete body; CC25--30 already provide the ordinary variational witness and a nonnegative-coefficient Wick upper variance; its full-plane covariance interpretation remains optional and its PK ancestry was not independently read here | `0f31bc91afb452a16bf23c863f7caef3dbb7d0ac` |
| Peer [PV](https://github.com/TheorySwampland/ising-model/blob/f448e5b75fcc51c72009b23e40c09a26c3532a05/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch28-range-tracked-plane-projection.md) | Complete body; PV14--17 already state the ordinary projection and exact predictor error, and PV5--13 explicitly track slowly growing local range; neither is claimed new here | `94cc6f3b3690d1b07eac4194900b875fa3f1c322` |

The prior owned proofs are unchanged from the published owned baseline.
The QR and PL source identities were checked from their full local
bytes. The two peer source bodies were read through immutable GitHub
commit references and used read-only. The peer source reviews and more
distant ancestors were not presented as newly audited here. No new
external inequality or literature priority claim is a premise of NP4,
NP12, or the exact matrix algebra NP20--25.

Root assigned exploration of dense and nonlocal plane quadratics and
requested a concrete actual-Gram improvement beyond QR/PL. This author
derived the checkerboard derivative identity, its variance and degree
consequences, the retained row-covariance comparison, and the signed
inverse-sum metric with its diagonal correction. Root supplied no
mathematical derivation of those steps during formation. A separately
assigned noncontributor must read the entire frozen manuscript before
an independent-review status is recorded.
