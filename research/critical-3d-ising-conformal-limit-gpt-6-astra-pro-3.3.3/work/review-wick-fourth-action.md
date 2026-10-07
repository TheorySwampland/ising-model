# Independent review of the sparse cubic Wick and fourth-cumulant actions

Date: 2026-10-07. Reviewer: current-mixing branch, Ising 3.3.3.
The main investigator assigned this complete non-author review.
All 578 lines of the frozen author manuscript were read and
WQ1–WQ54 were recomputed. No author, source, peer or index file
was edited.

## 1. Frozen target and acceptance scope

Reviewed manuscript:
[wick-fourth-action.md](../audit-native/cubic-wick-quadrature/wick-fourth-action.md).

| Identity | Value |
|---|---|
| Author path | audit-native/cubic-wick-quadrature/wick-fourth-action.md |
| Bytes / lines | 29,048 / 578 |
| SHA-256 | 6573c4347e3dc94b28a3bcf29b112d0949322205ab070d5da99d2740c54a2059 |
| Git blob | 735a46bbee5cf07dc65238502370d89e41fd2891 |
| Complete scope checked | WQ1–WQ54; Sections 1–10 |

**Accepted as stated. No required mathematical or scope correction
was found.** WQ44 gives complete finite-lattice mean residuals
under the planar power upper bound. WQ13 identifies the two
continuous actions on fixed smooth finite-rank cubic trials after
the prescribed free-volume limit and on the selected actual
\((P)+(R)\) law subsequence. WQ53 correctly identifies those
trials as complete-covariance normal-ordered cubics of the noisy
record, including convergence of all fixed mixed moments.

The theorem retains fixed intensity, deterministic pre-mask
coefficients, the original observation probabilities and the same
spin law in every finite formula. It does not assert convergence
for arbitrary mask-adaptive optimizing coefficients or a complete
posterior limit. In particular it does not silently replace the
shared mask in tensor products by independent copies.

## 2. Actual-law and kernel prerequisites

I checked the premises in WQ1–WQ6 against SL8–SL15, CP3 and AS16.
The finite probabilistic part uses only
\[
 G_N(z,w)\le G_\infty(z,w)\le C(1+|z-w|_\infty)^{-p},
 \qquad 1<p<3/2,
 \tag{RWQ1}
\]
on the plane and \(G_N\le1\). The full-model \((P)+(R)\)
premises and one selected actual joint field/trace law are invoked
only for the continuous identification. CP3 supplies the
constant conversion of the fixed-power normalization to the
already studied block-normalized tangents. The directly read AS16
statement gives all separated cell point kernels along that same
law sequence, including coplanar configurations.

The fourth cumulant is a finite algebraic combination of the
fourth moment and products of second moments. Therefore the
separated-kernel statement applies to it. NK23–NK24 provide a
common integrable four-cycle majorant for its square. Combined
with the local uniform convergence, this proves the strong
\(L^2\) passage asserted in WQ5. The same small-diagonal bound
precludes a fourth-cumulant contact contribution in the trace
test passage. Bare weak moment convergence would not suffice;
the author explicitly does not use that implication.

The actual observation probabilities and coefficients are
\[
 \pi_z=1-e^{-\alpha c^2a^{2-p}\rho(az)},\qquad
 b_a=a^{p/2}/c,\qquad t_S=b_a^3h(aS).
 \tag{RWQ2}
\]
SL14 gives \(A=\alpha\tau(\rho\,\cdot)+\sqrt\alpha W_\rho\)
and \(\operatorname{Cov}A=\alpha B_\alpha\), with
\(B_\alpha=I+\alpha C\). The noise is independent of the entire
selected joint body/plane law. The covariance operator \(C\)
is bounded by its absolute row integrals when \(p<2\); it is
not assumed Hilbert–Schmidt in the \(p>1\) range.

## 3. Uniform mask moments and the dependent-error step

The bounds in WQ15 follow from the planar sums
\[
 \sum_{w}G_N(z,w)^2\le s_2<\infty,\qquad
 \sum_{w\in\Lambda_a}G_N(z,w)\le Ca^{p-2}.
 \tag{RWQ3}
\]
In SR8 the constants in
\[
 P(g_B>M_0+R)\le\min(1,Ca^{\theta R-2})
 \tag{RWQ4}
\]
are uniform in \(R,a,N\). For sufficiently large fixed \(R\),
\(a\le1/2\) bounds this by an exponential function of \(-R\).
Tail integration proves every fixed positive moment of \(g_B\).
The falling-factorial identity
\(E(|B|)_j\le\lambda_a^j\), together with
\(b_a^2\lambda_a\le C\), gives every fixed moment of
\(Q_a=b_a^2|B|\). Hölder bounds all fixed mixed polynomial
moments of \(g_B,Q_a\). This derivation does not require these
two quantities to be independent.

For clarity, I rechecked the two consecutive Cauchy–Schwarz
steps in WQ18:
\[
 E X^2Y^2
 \le (E X^2)^{1/2}(E X^2Y^4)^{1/2}
 \le (E X^2)^{1/2}(E X^4)^{1/4}(E Y^8)^{1/4}.
 \tag{RWQ5}
\]
Thus a squared error \(O(a^\gamma)\) loses at most the displayed
factor \(1/2\) in its exponent when multiplied by another
polynomially controlled norm. The high moments needed in the
later tensor telescoping bounds are indeed supplied by WQ17.
All uses of this mechanism preserve the common mask.

## 4. Single covariance action and its diagonal term

For \(v_z=b_af(az)\), the correct conditional disjoint-row mean
is
\[
 s_a(az)=f(az)+\sum_{w\ne z}\pi_wG_N(z,w)f(aw).
 \tag{RWQ6}
\]
The first summand is \(G_N(z,z)f(az)\) with \(G_N(z,z)=1\),
and is not multiplied by another observation probability.
The centered off-diagonal variables are independent of the
row indicator \(\xi_z\), so
\[
 E\|G_Bv-bs_a\|^2
 \le Cb_a^2\lambda_a\pi_{\max}s_2
 \le Ca^{2-p}.
 \tag{RWQ7}
\]
This reproduces WQ20 with the correct exponent.

The means are uniformly bounded by RWQ3. Their cell integral
normalization is exact because
\(\pi_wG_N(z,w)=\alpha a^2\rho_a(aw)g_{a,N}(az,aw)\).
After free-volume exhaustion, \((R)\) applies outside a fixed
physical diagonal. The excluded neighborhood has row integral
at most \(C\varepsilon^{2-p}\), uniformly in the mesh.
This proves WQ23 uniformly on the output compact set.
Convolution of the locally integrable Riesz distribution with
the smooth compactly supported \(\rho f\) is smooth, so its
usual values cause no sampling ambiguity.

The actual vector and its deterministic-row comparison have
norms bounded by \(C g_BQ_a^{1/2}\) and \(CQ_a^{1/2}\).
This verifies the precise moment bounds used when the
single-row error appears inside a tensor product.

## 5. The full ordered pair operator and all repetitions

I independently checked the formal-label extension in
WQ26–WQ28. At zero field the binary log-moment identity gives
\[
 U_4(x,x,a,b)=-2G_{xa}G_{xb}
 \tag{RWQ8}
\]
even if additional labels coincide. The two cross-pair bounds
for four distinct sites imply the stated sum bound. If a
repeated label occurs across the input/output partition, for
example \(u=x\), one needs
\[
 G_{yv}\ge G_{yx}G_{xv},
 \tag{RWQ9}
\]
which is the finite GKS inequality for
\(\sigma_y\sigma_x\) and \(\sigma_x\sigma_v\).
It makes
\(G_{xx}G_{yv}+G_{xv}G_{yx}\ge2G_{xy}G_{xv}\).
Within-pair repeats give equality, and this also covers every
further repeated-label case. Hence on the complete ordered
pair space,
\[
 |U_4(x,y,u,v)|
 \le G_{xu}G_{yv}+G_{xv}G_{yu},\qquad
 \|\mathcal K_{4,B}\|\le2g_B^2 .
 \tag{RWQ10}
\]
The signed operator estimate follows by applying the nonnegative
right side to the absolute coefficient vector; it is not an
unjustified positive-semidefinite comparison.

The input diagonal vector has squared norm
\(O(b_a^4|B|)\). RWQ10 and the mask moments give its complete
image squared norm \(O(a^p)\), including all output rows.
Thus WQ29 does not require a Hilbert–Schmidt estimate on a
repeated-source stratum.

For distinct unordered input/output pairs, the proposed
overlap majorant
\[
 M_2=2\sum_xR_x^*v_xv_x^TR_x,\qquad
 \|M_2\|\le4s_2
 \tag{RWQ11}
\]
is positive and has nonnegative entries. On a three-site
overlap its entry is exactly \(2G_{xy}G_{xz}\).
On \(S=T=\{x,y\}\) its entry is \(4G_{xy}^2\), while
\(|U_4(x,y,x,y)|=2G_{xy}^2\). Thus it majorizes the complete
overlap matrix entry by entry. The implication
\[
 \|\mathcal O d\|^2
 \le\|M_2\|\,|d|^TM_2|d|
 \tag{RWQ12}
\]
is valid because \(|\mathcal O d|\le M_2|d|\) coordinatewise
and \(M_2^2\preceq\|M_2\|M_2\).

I expanded the expectation in WQ32. With
\(d_{\{u,v\}}=2b_a^2f_uf_v\), its two collision classes have
the following upper costs, up to fixed constants:

| Distinct observed sites | Lattice sum | Mask weight | Result after \(b_a^4\) |
|---|---|---|---|
| Three | \(|\Lambda_a|R_1^2\), \(R_1\le Ca^{p-2}\) | \(\pi_{\max}^3\le Ca^{6-3p}\) | \(Ca^p\) |
| Two | \(|\Lambda_a|s_2\) | \(\pi_{\max}^2\le Ca^{4-2p}\) | \(Ca^2\) |

Each repeated site receives one Bernoulli factor. Ordered
output pairs only multiply the norm by two. These facts
prove the claimed \(O(a^p)\) overlap action bound.

## 6. Disjoint pair fluctuations and the pair mean

The degree-two variance proof in WQ33 was recomputed
independently of its BF analogy. For unordered disjoint
input pairs \(T,T'\), their Bernoulli covariance is zero.
For nonempty intersection it equals
\(\pi_{T\cup T'}(1-\pi_{T\cap T'})\).
After \(2|xy|\le x^2+y^2\), the probability sum for a fixed
\(T\) is bounded by
\(\pi_T(1+2\lambda_a)\): the one identical pair contributes
one, and an intersection of size one chooses either of its
two sites and one new site.
Independence from the output pair therefore gives
\[
 E\sum_S\xi_S|R_S|^2
    \le L^2(1+2\lambda_a)
          \sum_{S\cap T=\varnothing}\pi_S\pi_T|K_{S,T}|^2.
 \tag{RWQ13}
\]
The coefficients are deterministic as required. With
\(L=O(b_a^2)\), the NK24 weighted budget gives \(O(a^p)\).

The mean is correctly written as an ordered input sum in
WQ35. Its coefficient \(b_a^2\) equals the unordered
coefficient \(2b_a^2\) after counting the two input orderings.
The exact normalization is
\[
 \pi_u\pi_vU_{4,N}(x,y,u,v)
       =\alpha^2a^4\rho_a(au)\rho_a(av)
                     u_{4,a,N}(ax,ay,au,av).
 \tag{RWQ14}
\]
There is no missing \(c\) or additional \(1/2\).

The full pair mean \(m_a\) in WQ37 is uniformly bounded:
RWQ10 bounds its absolute integral by the sum of two products
of uniformly bounded covariance row integrals against
\(|\rho_af_a|\). The difference between the all-distinct mean
and this full cell kernel mean has squared \(L^2\) cost
\(O(a^{\eta_4})\), \(0<\eta_4<2-4p/3\), by the NK repeated-cell
bound and input Cauchy–Schwarz.
For the ordered output pair the exact coefficient norm is
\[
 b_a^4\sum_{x\ne y}\pi_x\pi_y|F_a(ax,ay)|^2
  =\alpha^2\int_{\text{distinct row cells}}
             \rho_a(x)\rho_a(y)|F_a(x,y)|^2\,dx\,dy.
 \tag{RWQ15}
\]
This is WQ38; it deliberately has no unordered \(1/2\).

The input diagonal, pair overlap, disjoint fluctuation and
mean comparison cover all input possibilities when the
output pair is distinct. Since \(\eta_4<p\) in the stated
range, their combination proves WQ39. No output-diagonal
estimate is needed in its later use by a distinct output triple.
Both this pair error and its comparison vector have the
polynomial high-moment control required by RWQ5.

## 7. The tensor factors \(3/2\), \(1/2\), and shared-mask products

The isometry \(J\) uses six permutations with coefficient
\(1/\sqrt6\). For any two distinct-site triples \(S,T\),
whether or not they overlap,
\[
 W_B=J^*G_B^{\otimes3}J,\qquad
 D_B=\frac32J^*(G_B\otimes\mathcal K_{4,B})J .
 \tag{RWQ16}
\]
For the second identity, after fixing the distinguished
\(i\in S,j\in T\), the remaining pairs have two orderings
each. Thus the unmultiplied compression counts that term
with multiplicity \(4/6=2/3\). This verifies \(3/2\) exactly.
Overlaps between \(S,T\) do not alter this count, because each
triple separately has three distinct coordinates.

For \(h=f^{\otimes3}\), filling the ordered input tensor to
\(6^{-1/2}(b_af)^{\otimes3}\) adds at most \(C|B|^2\)
repeated-index entries. Its squared coefficient norm is
\(O(b_a^6|B|^2)\). The two operator norms are at most
\(g_B^3\) and \(3g_B^3\), so
\[
 E(\text{squared filling error})
       \le Cb_a^6E[g_B^6|B|^2]
       =Cb_a^2E[g_B^6Q_a^2]\le Ca^p.
 \tag{RWQ17}
\]
The filling operation changes only repeated input coordinates;
it deletes no shared input/output observation.

Writing \(V=G_B(b_af)\) and
\(U=\mathcal K_{4,B}(b_a^2f\otimes f)\), the filled outputs are
\[
 \prod_{i=1}^3V_{x_i},\qquad
 \frac12\sum_{i=1}^3V_{x_i}U_{x_jx_k}.
 \tag{RWQ18}
\]
The latter factor is
\((3/2)\times(1/\sqrt6)^2\times2=1/2\).
The pair vector \(U\) is symmetric in its row coordinates.

Tensor telescoping bounds the Wick error by
\[
 C\|V-bs_a\|(\|V\|+\|bs_a\|)^2 .
 \tag{RWQ19}
\]
For \(D\), the two replacements have bounds
\[
 C\|V-bs_a\|\|U\|,\qquad
 C\|bs_a\|\|(U-b_a^2\alpha^2m_a)_{x\ne y}\|.
 \tag{RWQ20}
\]
Only distinct output pairs appear in the second expression;
the first may use the norm of the complete pair vector, already
controlled by RWQ10. All accompanying factors have fixed
polynomial moment bounds in \(g_B,Q_a^{1/2}\).
Applying RWQ5 yields precisely the exponents
\((2-p)/2\) and \(\eta_4/2\) in WQ44. In particular no step
factors the expectations of errors formed from the same mask.

The finite deterministic means are therefore
\[
 w_a=s_a^{\otimes3},\qquad
 d_a(\mathbf x)=\frac{\alpha^2}{2}
                     \sum_i s_a(x_i)m_a(x_j,x_k),
 \tag{RWQ21}
\]
with the complete finite-lattice squared errors stated in WQ44.

## 8. Continuous actions, cell means and the ordered limits

At each fixed mesh all spin coordinates and masks used above
are finite. Their moment limits pass the finite estimates to
the prescribed infinite free state before the mesh changes.
Under WQ5, the uniform convergence of \(\rho_a,f_a\) and input
Cauchy–Schwarz give
\[
 m_{a,\infty}\longrightarrow
      \mathcal U_4(f\otimes f)
                \quad\text{in }L^2(K_+^2).
 \tag{RWQ22}
\]
The means are uniformly bounded in absolute value, while
\(s_{a,\infty}\to B_\alpha f\) uniformly. This proves WQ46
strongly in the three output variables.

For any symmetric step error the exact unordered triple metric
is
\[
 E\|\mathcal I_{3,a}F_a\|^2
  =\frac{\alpha^3}{6}
     \int_{\text{distinct three row cells}}
               \rho_a^{\otimes3}|F_a|^2.
 \tag{RWQ23}
\]
Ordinary cell averages are local \(L^2\) contractions and converge
strongly to the identity as arbitrary real \(a\downarrow0\).
The fixed compact margin ensures that every relevant cell lies
in the region where the output kernel is defined; its
irrelevant exterior extension causes no norm issue.
Combining these facts with WQ44 gives WQ13. Its continuous
actions are exactly
\[
 \mathcal W_\alpha=B_\alpha^{\otimes3},\qquad
 \mathcal D_\alpha=\frac{3\alpha^2}{2}
                  \operatorname{Sym}(B_\alpha\otimes\mathcal U_4).
 \tag{RWQ24}
\]
No arbitrary \(L^2\) representative is sampled at lattice sites.
Polarization is valid for the specified finite symmetric tensor
core and introduces only a finite number of fixed smooth trials.
It does not claim a uniform pointwise coefficient bound on all
Hilbert tensors or on optimizing mask-dependent vectors.

## 9. Complete normal ordering and all fixed mixed moments

I checked the full covariance statement WQ49 separately.
Comparing the second covariance-action vector to its row mean
uses RWQ7 and the dependent-error bound. The remaining scalar
Bernoulli quadrature has variance at most
\(Cb_a^4\lambda_a=O(a^p)\). Its mean tends to
\(\alpha\langle f,B_\alpha g\rangle_H\).
Uniform high moments follow from
\(|V_{a,B}(f,g)|\le C_{f,g}g_BQ_a\).
Interpolation therefore upgrades the resulting convergence in
probability or \(L^2\) to every fixed finite \(L^q(P_B)\).

The formal repeated-label features satisfy
\(\zeta_{iij}=-2G_{ij}\sigma_i\) and
\(\zeta_{iii}=-2\sigma_i\). Exactly two equal labels have three
placements of the singleton. Thus their total contribution is
\(-6\sum_i f_i^2\sum_{j\ne i}G_{ij}f_j\,\sigma_i\);
adding the all-equal term gives exactly
\[
 R_a(f)=b_a^3\sum_{i\in B}
           [-6f_i^2(G_Bf)_i+4f_i^3]\sigma_i .
 \tag{RWQ25}
\]
This verifies both coefficients in WQ51. It also verifies the
sign in WQ53: the distinct-triple sum is one sixth of the full
normal-ordered cubic minus this repeated-index contribution.

The coefficient vector \(r\) of \(R_a\) obeys
\[
 \|r\|_2^2\le Cb_a^6(1+g_B)^2|B| .
 \tag{RWQ26}
\]
Hence its variance is bounded by the right side multiplied by
\(g_B\), proving WQ52. The statement about higher fixed moments
can be made explicit using the finite positive-source Wick
bound on absolute coefficients:
\[
\begin{split}
 E_N|R_a|^{2m}
 &\le(2m-1)!!\,(|r|^TG_B|r|)^m\\
 &\le C_m[b_a^6g_B(1+g_B)^2|B|]^m .
\end{split}
\tag{RWQ27}
\]
After mask expectation, \(b_a^6|B|=b_a^4Q_a\) and the common
moments give
\[
 E_BE_N|R_a|^{2m}\le C_m a^{2pm}.
 \tag{RWQ28}
\]
This controls the signed coefficients without replacing their
absolute-coefficient envelope by their possibly smaller true
variance.

The same Wick argument gives every fixed moment of \(A_a(f)\)
uniformly, using \(g_BQ_a\). The fixed body and plane tests have
uniform moments of every order from the actual power bound and
absolute-test Wick envelopes. Consequently the stable joint
SL14 convergence, WQ49, RWQ28 and Hölder justify the polynomial
passage jointly with the whole selected body/plane law, and
uniform integrability gives every fixed mixed moment in WQ53.
No independence of \(A_a\) and its random mask covariance is
assumed; the latter converges to a deterministic covariance in
every fixed \(L^q\).

The limiting normal ordering is with the full
\(\operatorname{Cov}A=\alpha B_\alpha\), including the identity
noise contribution. Removing that term would give a different
feature and would destroy both WQ53 and the continuous
independent-noise coercivity convention.

## 10. Cross-check of the continuous Gram coefficients

The coefficient metric in RWQ23 times the Wick action in
RWQ24 is
\[
 \frac{\alpha^3}{6}B_\alpha^{\otimes3}
       =\frac16(\operatorname{Cov}A)^{\otimes3}.
 \tag{RWQ29}
\]
For the mixed covariance-times-fourth-cumulant action it is
\[
 \frac{\alpha^3}{6}\,\frac{3\alpha^2}{2}
       \operatorname{Sym}(B_\alpha\otimes\mathcal U_4)
  =\frac{\alpha^4}{4}
       \operatorname{Sym}((\operatorname{Cov}A)\otimes\mathcal U_4).
 \tag{RWQ30}
\]
These match the independently reviewed CG11 coefficients
\(6/36\) and \(9/36\). This is an independent normalization
check only; the CG theorem is not needed in the WQ proof.
The sixth-cumulant contribution to the complete cubic Gram
remains a separate block and is not implicitly set to zero.

## 11. Source identity and exact limits of this acceptance

The frozen author hash and all source hashes below were verified.
The relevant source sections were read directly during this review
or the immediately preceding CG/KQ review; the mathematical
calculations above do not rely on an acceptance label.

| Source | Frozen SHA-256 | Read/use scope |
|---|---|---|
| Own sparse-plane-linear-observation.md | 5c0eccff5905fd707015010bde3cd6d4954a27d657caabc9f58e1d3a51138c19 | SL8–SL15 actual mask, selected law, stable Gaussian noise and its scope |
| Own cubic-boundary-extension.md | e89224c39a582d2e88160604b25efddcf5535b6d6d3e9e80b73e1e723e98d411 | CP3 and same-law trace paragraphs, fixed-power/block normalization and free-volume order |
| Own analytic-four-point-shape.md | 10b95972f27d16601bd30eb6979bf45e7ea31ad06c600a574643f0c0fb172d39 | AS16 and the surrounding all-separated-configuration statement |
| Sparse row norm, SR | 9d0953e2f6fe03123191a96d50dba31d52eaf14329c60e244cd9ebae3237df67 | Complete finite tail mechanism; all moments rederived above |
| Normal-ordered kernel notes, NK | 772ae11f613ce91a855d49d1270bfa41aed8278474df0a5c53b322752753aa51 | NK3, NK23–NK24 repeated-label four-point bound, common grid majorant and small-diagonal rate |
| Disjoint triple fluctuations, BF | 768d94b5c2ebd0f3d1cabb51e2f2d708cfc30cbdd37dfe3bd56826972a28ec36 | Finite Bernoulli mechanism; WQ33 independently checked in its pair version |

The primary finite switching source remains
[Aizenman–Duminil-Copin, Sections 3.1–3.2](https://arxiv.org/html/1912.07973v4#S3),
as read in the earlier companion current audits. The repeated-label
extension needed here was additionally checked directly through
RWQ8–RWQ10. The historical analytic/rotation proof chain behind
AS16 is retained as an attributed source interface, not represented
as newly reproved from its beginnings by this action review.

The accepted conclusions fix the profile, intensity and actual
law sequence, use all real meshes in that sequence, and take the
free outer-volume limit first. The finite estimates are uniform
over containing boxes; the limiting-kernel assertions require
the stated \((R)\) and same-law source. They supply the two fixed
trial action blocks and their field meaning. They do not by
themselves justify exchanging dense approximation, optimization,
inverse matrices, bad-mask limits or an intensity limit with the
mesh limit. The complete target/source, inverse-stability and
variational arguments remain separate.

No original critical exponent, strict non-Gaussian amplitude,
all-mesh fixed-power law limit, complete boundary sufficiency or
conformal covariance has been deduced from these action estimates.
The author manuscript remains unchanged at the frozen hash.


## Publication adoption record

The root read all 578 author lines and all 529 lines of this complete non-author review. The [adopted source](wick-fourth-action.md) changes only its opening review status and appends a publication/source-location note. All preceding review bytes are preserved, including the exact frozen author and source identities. The Wick and covariance-times-fourth actions, their shared-mask estimates, and the exact full-covariance normal-order meaning are unchanged. The continuum statements retain the one selected actual law.
