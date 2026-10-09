# Batch 12: finite clock comparison intake and the revised thermal frontier

Unit: Ising 3.3.6. Reader and reconstruction: root. Date: 2026-10-09, Asia/Shanghai. This is an adoption and source-scope record, not a new clock theorem or a claim of priority.

## 1. Exact objects read

The complete two objects below were fetched at immutable main commit
`b30254c00b4bf9e5e6e52951ba0e11b69f0fa8d9`, checked against the complete Git tree, and read in full. Their exact bytes are embedded in [the root intake archive](../input/batch12-peer-intake.json).

| Object in the read-only Defect unit | Git blob | UTF-8 bytes | SHA256 |
| --- | --- | ---: | --- |
| `work/signed-energy-product.md` | `4b31d0e121b4678328a042b8ca4518afc62bb4b0` | 11241 | `2a3c6eef0db2f492692cfa6b7361482433ebbaad7b013b422488c223f8add4f5` |
| `msg/signed-energy-product-review.md` | `ea7d2b39e8d9b95ac7eef359b0dc595babf773ef` | 9803 | `05986342cb7a4136782fc46922cd8bb50e5c240f15c409275679bab60f04f6b6` |

The adopted premise is the self-contained **finite** proof in equations (2)–(16): finite-group positivity, normalized cosine-character comparison, and the fourth-Ursell identity. The later signed Gibbs-state uniqueness, conditioned-current phase and rung applications were read but are not needed or adopted here. Their antecedents have not been newly audited in this batch.

The complete general matching proof and review of peer Ising 3.3.3 were also read at this intake commit. Their independent three-charge proof of the \(9/4\) inequality is checked in [the thermal intake](../work/batch12-thermal-fixed-matching-intake.md). Its stronger constant-two discussion correctly names this clock input. The peer reports that Ising 3.3.1 QL had already composed the clock comparison with this unit's TD/CH identities to obtain the strongest initial tensor constants. QL itself is not a newly adopted premise here: the short composition below uses the full clock proof and the already reviewed TD/CH manuscripts directly, and credits the reported earlier composition.

## 2. Reconstruction of the finite normalized comparison

Let the finite single-spin Ising law have zero external field and real pair couplings \(L_e\). Take two independent replicas and set
\[
 z_x=e^{i\theta_x}
 =\frac{e^{-i\pi/4}}{\sqrt2}(\sigma_x+i\tau_x).
 \tag{CKI1}
\]
This bijects the four spin pairs with the four fourth roots of unity. Its interaction identity is
\[
 \sigma_x\sigma_y+\tau_x\tau_y
 =2\cos(\theta_x-\theta_y).
 \tag{CKI2}
\]
Thus the replicated law is exactly a four-state clock law, with exponent \(2\sum_eL_e\cos(\theta_x-\theta_y)\). Neither a mean-field replacement nor a new normalization is present.

For an integer charge vector \(q\), write \(f_q(\theta)=\cos(q\cdot\theta)\). To check the needed positivity, lift two uniform clock configurations using \(a,b\in(\mathbb Z/8\mathbb Z)^V\) with equal coordinate parities:
\[
 \theta=\frac{\pi}{4}(a+b),\qquad
 \phi=\frac{\pi}{4}(a-b).
\]
There are \(32\) allowed pairs at each vertex and exactly two preimages of every ordered clock pair. Conditional on the common parity vector, \(a\) and \(b\) range independently over the same coset. In a product of \(m\) character sums or differences, with \(r\) differences, trigonometric factorization therefore gives
\[
 E_0\prod_{\ell=1}^{m}
 \bigl(f_{q_\ell}(\theta)+\epsilon_\ell f_{q_\ell}(\phi)\bigr)
 =
 \frac{2^m(-1)^r}{32^{|V|}}
 \sum_p\left(\sum_{a\equiv p\ (2)} F(a)\right)^2.
 \tag{CKI3}
\]
Here \(F\) contains the cosine factors for sums and sine factors for differences. If \(r\) is odd, inversion in each coset reverses \(F\) and every inner sum is zero. If \(r\) is even, the expression is nonnegative. This includes repeated and zero charges. At \(m=0\) the right side is one, checking the covering normalization.

For two coupling fields \(J\ge |K|\), the mixed exponent is
\[
 2J_eg_e(\theta)+2K_eg_e(\phi)
 =(J_e+K_e)(g_e(\theta)+g_e(\phi))
 +(J_e-K_e)(g_e(\theta)-g_e(\phi)).
 \tag{CKI4}
\]
Every scalar coefficient is nonnegative. Expanding its exponential, with either target sum or target difference inserted, permits (CKI3) term by term. Absolute convergence follows from bounded characters on a finite space. Crucially the integral equals
\[
 \mathcal Z_J\mathcal Z_K
 \left(\langle f_q\rangle_J^{\rm clk}
 \mathbin{\pm}\langle f_q\rangle_K^{\rm clk}\right),
\]
where **both** partition factors are retained and strictly positive. Hence
\[
 |\langle f_q\rangle_K^{\rm clk}|
 \le \langle f_q\rangle_J^{\rm clk}.
 \tag{CKI5}
\]

For four formal spin positions, zero-field replica independence in (CKI1) gives
\[
 E_L^{\otimes2}\operatorname{Re}(z_1z_2z_3z_4)
 =-\frac12 U_{4,L}(1,2,3,4).
 \tag{CKI6}
\]
The coefficient is checked by the two all-in-one-replica terms and the six two-two assignments. The phase \(e^{-i\pi}=-1\) and factor \(1/4\) give \(-U_4/2\). Formal arguments are kept until each moment is formed, so collisions require no separate limiting construction. Applying (CKI5) proves the adopted result
\[
 |U_{4,K}(1,2,3,4)|\le -U_{4,J}(1,2,3,4),
 \qquad J\ge |K|.
 \tag{CKI7}
\]

This is an actual normalized finite-law comparison. The disputed restricted auxiliary inequality in the earlier CJN intake is not used.

## 3. Consequences for this unit's exact source

For \(J'\le J\), both nonnegative, (CKI7) gives
\[
 0\le -U_{4,J'}(\mathbf x)\le -U_{4,J}(\mathbf x).
 \tag{CKI8}
\]
On finite graphs, all these functions are analytic in finite couplings. Differentiating on the right at a zero coupling, or at an interior nonnegative coupling, therefore yields
\[
 \partial_{xy}U_4(\mathbf x)\le0.
 \tag{CKI9}
\]
A missing pair can be added. If \(x=y\), its spin product is constant and the derivative is zero. Repeated observation labels retain their formal meaning.

For a fixed nonnegative source \(X=\sum_xw_x\sigma_x\),
\[
 e^{hX^2}
 =
 e^{h\sum_xw_x^2}
 \exp\!\left(2h\sum_{x<y}w_xw_y\sigma_x\sigma_y\right).
\]
Consequently the normalized **physical pair-coupling tilt** has
\[
 D_XU_4(\mathbf x)\le0,\qquad h\ge0.
 \tag{CKI10}
\]
At each nonnegative \(h\), this follows by applying (CKI9) at the changed zero-field ferromagnetic pair law. The constant diagonal cancels from its partition ratio. This statement is about that specified physical tilt; it does not identify the Gaussian allocation posterior with such a tilt.

For any fixed nonnegative source on a finite graph, write
\[
 C=EX^2,\qquad
 K_X=-\frac12\kappa_4(X)
 =\frac{3C^2-EX^4}{2},\qquad
 \delta=K_X/C^2.
\]
Pointwise (CKI8), followed by nonnegative source smearing, also gives
\[
 K_X(J')\le K_X(J)\quad(J'\le J).
 \tag{CKI11}
\]
It does **not** assert monotonicity of the normalized \(\delta\), because \(C\) changes with the coupling.

The existing [TD](../work/source-cumulant-thermal-decomposition.md) identity is
\[
 L=P+R,\quad
 R_J=\frac{u_JG_J}{C}D_XU_4(J),\quad
 0\le P\le S,\quad -R\le2S,\quad
 \|S\|_{\rm HS}\le24\sqrt A.
\]
The new-to-this-unit adoption (CKI10) supplies the previously unaccepted premise \(R\le0\). Therefore
\[
 |L|\le2S,\qquad
 \boxed{\|L\|_{\rm HS}^2\le2304A.}
 \tag{CKI12}
\]
The already reviewed [CH](../work/connected-observation-hierarchy.md) fourth-derivative identity then yields
\[
 \boxed{V_m''''(0)\le2496A.}
 \tag{CKI13}
\]
These constants and this composition have prior peer attribution; this record updates this unit's justified frontier.

## 4. Critical passage and the exact remaining gap

The required extension begins with fixed finite source support and a fixed finite observation set. Finite free-box moments converge to the prescribed critical free-state moments. Fixed limiting admissible strengths remain admissible in the boxes: \(M_\Lambda\) is a covariance matrix, and its nonnegative entries are bounded by those of \(M\), so
\[
 v^TM_\Lambda v\le |v|^TM|v|\le\|v\|^2.
\]
No Loewner comparison \(M_\Lambda\preceq M\) is asserted.

Next fix a nonnegative \(\ell^1\) source in the actual critical state and truncate it. Spin sums converge uniformly by their omitted \(\ell^1\) tail. \(C\), all required source moment polynomials, and the finite tensors converge, with a positive limiting \(C\). This supplies the complete Gaussian source at each fixed real scale. It also justifies a fixed bounded physical tilt by dominated convergence, when that tilt is the object being considered.

At a fixed finite observation set, the original Gaussian experiment has posterior density proportional to \(\exp(h\cdot q)\) relative to the original allocation law (the quadratic observation term is constant because \(q_i^2=1\)). In the two original spin layers, this inserts possibly signed interlayer couplings. Its joint law is not a pair of independent replicas of a single zero-field positive pair model. Applying (CKI10), or the six-point matching theorem, to that posterior as though it were such a model would change the hypothesis. The earlier posterior covariance obstruction remains valid.

Thus the initial M4 and fourth-tensor gap is now closed by credited finite input. The scale-uniform positive-time estimate
\[
 V_m(t)\le K_{\rm ev}t^2A
\]
on a fixed interval is still unproved for the intended full critical source and growing observations. Raw fourth monotonicity does not itself compare \(\delta\) with the optimized linear quantity \(\mathcal O\), nor establish the actual spatial lower-growth input.

## 5. Review and provenance boundary

The full original theorem and its independent written review support the adoption. Root separately reconstructed every finite step used above. This is not counted as a new theorem developed by this unit, or as a second review vote for the same original review. The primary Ginibre paper was not opened in this intake; no claim is made about its exact historical formulation. The finite proof actually used is supplied and archived in full.

The B9 restricted auxiliary counterexample, B10 single-root loss and B11 six-root loss are preserved unchanged. They concern other proposed proofs or upper bounds and do not contradict (CKI7). The [forest-cover transfer](../work/batch12-forest-cover-transfer.md) uses the newly accepted raw monotonicity with its exact normalization.

