# Block collision contraction and positive-density complete fourth-point separation

Date: 2026-10-07 UTC. Unit: **Ising 3.3.3**. Author: root investigator. The complete non-author [review](review-fourth-block-collision-separation.md) independently checks BC1–BC31, including BC1a and the record-set density proof. No mathematical repair was required.

The actual critical nearest-neighbor Ising four-point defect has a nonzero subsequential normalized kernel giving zero mass to **every pair-collision diagonal**. More quantitatively, for any \(0<\gamma<59/12\), there is a closed set \(\mathcal E_\gamma\) of real widths such that
\[
\limsup_{\substack{N\to\infty\\N\in\mathcal E_\gamma}}
\Pi_N\!\left(\min_{1\le i<k\le4}|X_i-X_k|\le\varepsilon N\right)
\le C_\gamma\varepsilon^{\gamma/3}
\quad(0<\varepsilon<1/\sqrt{72}).
\tag{BC1}
\]
Its lower logarithmic density satisfies
\[
\boxed{\underline d_{\log}(\mathcal E_\gamma)
\ge\frac{59/12-\gamma}{9-\gamma}>0.}
\tag{BC1a}
\]
Here \(\Pi_N\) is the original Gaussian-weighted, defect-normalized ordered four-endpoint law, including all repeated marks. For example, \(\gamma=2\) gives collision exponent \(2/3\) on a set of lower logarithmic density at least \(5/12\); \(\gamma=4\) gives exponent \(4/3\) and density at least \(11/60\). The selected widths are the running-record set of an explicitly defined relative-coordinate Gaussian sum.

The finite addition is a block collision inequality: for a symmetric nonnegative four-tensor whose every fixed-pair matrix is positive semidefinite,
\[
P(\text{marks 1 and 2 occupy the same cell})^3
\le P(\text{all four marks occupy the same cell}).
\tag{BC2}
\]
The original Ding–Song–Sun covariance maximum supplies precisely this matrix positivity for the actual four-point defect. Combining BC2 with a record-scale argument strengthens the already published off-full-diagonal conclusion to zero mass on the union of all six pair diagonals, on a selected subsequence. The earlier growth and compactness theorems retain their attribution.

The normalizer is \(V_N^2B_N\). A positive limit after division by \(B_N\) does not give a positive unnormalized fourth amplitude. No lower bound for \(\liminf B_N\) or \(\limsup B_N\), full field law, fixed pure-power normalization, Euclidean rotation invariance, or special conformal covariance is established here.

## 1. Actual law and source inputs

All expectations are in the prescribed translation-invariant infinite-volume free, zero-field nearest-neighbor state on \(\mathbb Z^3\), at \(\beta_c\). Write
\[
\begin{split}
g(u)&=e^{-|u|^2/2},&w_N(x)&=g(x/N),\\
M_N&=\sum_x w_N(x)\sigma_x,&V_N&=E M_N^2,\\
K_4(x_1,x_2,x_3,x_4)&=-\kappa_4(\sigma_{x_1},\sigma_{x_2},\sigma_{x_3},\sigma_{x_4}),&
\mathcal K_N&=\sum_{x_1,\ldots,x_4}\prod_iw_N(x_i)K_4(x_1,\ldots,x_4),\\
B_N&=\mathcal K_N/V_N^2,&
\Pi_N(x_1,\ldots,x_4)&=\mathcal K_N^{-1}\prod_iw_N(x_i)K_4(x_1,\ldots,x_4).
\end{split}
\tag{BC3}
\]
Widths \(N\ge1\) are real. All sums at fixed \(N\) converge absolutely. The finite four-point sign, including repeated labels, gives \(K_4\ge0\). The crude bound \(K_4\le4\) follows directly from bounded spins and the three covariance products; no sharp four-point bound is needed below. Also \(K_4(x,x,x,x)=2\), so \(\mathcal K_N>0\).

The actual scale-growth inputs are
\[
\frac{V_N}{N^{13/3}}\longrightarrow\infty,
\qquad
N^{3/4}\log(2+N)B_N\longrightarrow\infty.
\tag{BC4}
\]
The first is the original susceptibility growth theorem, transferred to this Gaussian source. The second combines the already proved native capacity and weighted radial growth estimates. They are recorded together in the fixed source-flow file listed below. No exponent is inferred from these one-sided bounds.

Two existing compactness inputs will also be used:
\[
E_{\Pi_N}\exp\!\left(\frac1{4N^2}\sum_{i=1}^4|X_i|^2\right)\le81,
\tag{BC5}
\]
and subsequential compactness on all Schwartz tests of the positive tempered measures
\[
\mathfrak T_N
=\frac1{\mathcal K_N}\sum_{x_1,\ldots,x_4}
K_4(x_1,\ldots,x_4)\,
\delta_{(x_1/N,\ldots,x_4/N)}.
\tag{BC6}
\]
Every such extracted limit obeys
\(\mathfrak T(g^{\otimes4})=1\).

### Fixed sources and exact adopted scope

All peer paths in this table are read-only. The fixed reference for the four 3.3.2 source files is commit [a3514b234d3ada80f3469226d35216fef4c38659](https://github.com/TheorySwampland/ising-model/commit/a3514b234d3ada80f3469226d35216fef4c38659).

| Source | Fixed Git blob | Adopted scope |
|---|---|---|
| [Ding–Song–Sun, Corollary 1.3, equation (1.4)](https://arxiv.org/html/2107.09243v3) | Primary paper, reopened 2026-10-07 | Every finite graph, arbitrary real external field: each individual spin covariance is at most its zero-field value; no Loewner maximum for arbitrary signed spin combinations is substituted |
| Own [Gaussian heat/scale bridge](gaussian-heat-scale-bridge.md) | e6ef035f99f0058436c54cf3563d6a8c9a8a991e | GHSC5–GHSC10: fixed-pair Hessian deduction, original source law, widening comparison, exponential moment 81 |
| 3.3.2 [Gaussian law flow](https://github.com/TheorySwampland/ising-model/blob/a3514b234d3ada80f3469226d35216fef4c38659/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/gaussian-law-flow-gradient-energy.md) | 40df2e0064ab7415e42bf4893a81209dc0cc439c | §6, especially (6.1) and the paragraph following (6.2a): the two credited actual growth inputs BC4 |
| 3.3.2 [Schwartz defect tangent](https://github.com/TheorySwampland/ising-model/blob/a3514b234d3ada80f3469226d35216fef4c38659/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/schwartz-defect-tangent.md) | 27ef8230523c78b41ca443801188119f90d42d78 | SD3–SD4 and SD18–SD20: positive source envelope, tempered kernel compactness, nonzero normalization; §5 preserves translation symmetry and fixed-pair positivity |
| 3.3.2 [Macroscopic spread](https://github.com/TheorySwampland/ising-model/blob/a3514b234d3ada80f3469226d35216fef4c38659/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/normalized-fourth-macroscopic-spread.md) | 8e7b30a201b60e074f42aa5628c495d289e46b01 | Original law and exact common-center reduction; MS12a and MS15 give the integrable-error upper bound 9 for the logarithmic derivative of the rooted relative sum; comparison with MS5–MS8 |
| 3.3.2 [Complete source separation](https://github.com/TheorySwampland/ising-model/blob/a3514b234d3ada80f3469226d35216fef4c38659/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/complete-source-separation.md) | 88943b1c8af6720db554adff6dc7441f037b48b7 | Comparison only: CS25 is an unconditional mesoscopic four-point estimate; CS30–CS31 impose regular variation and a uniform positive Binder bound for macroscopic separation |

The growth exponents and original-source compactness are not new claims. The finite block contraction and its record-scale application are the additions developed below. The scope comparison does not claim a complete survey of all unpublished work.

## 2. A finite four-tensor contraction

Let \(I\) be a finite set and let \(T_{abcd}\) be symmetric under all permutations, entrywise nonnegative, and such that
\[
(T_{abcd})_{a,b\in I}\succeq0
\quad\text{for each fixed }c,d\in I.
\tag{BC7}
\]
Set
\[
\begin{split}
m_0&=\sum_{a,b,c,d\in I}T_{abcd},&
m_2&=\sum_{a,b,c\in I}T_{aabc},\\
m_3&=\sum_{a,b\in I}T_{aaab},&
m_4&=\sum_{a\in I}T_{aaaa}.
\end{split}
\tag{BC8}
\]
Then
\[
\boxed{m_2^2\le m_3m_0,\qquad m_3^2\le m_4m_2.}
\tag{BC9}
\]
For the first inequality, fix \(a,c\) and use the positive semidefinite matrix with entries \(T_{bdac}\). Cauchy–Schwarz between the coordinate vector \(e_a\) and the all-ones vector gives
\[
\sum_bT_{abac}
\le\left(T_{aaac}\sum_{b,d}T_{bdac}\right)^{1/2}.
\]
Summing over \(a,c\) and applying scalar Cauchy–Schwarz yields
\[
m_2
\le
\left(\sum_{a,c}T_{aaac}\right)^{1/2}
\left(\sum_{a,c,b,d}T_{bdac}\right)^{1/2}
=\sqrt{m_3m_0}.
\]
All identifications use permutation symmetry; entrywise nonnegativity makes the sums have the stated sign.

For the second inequality, fix \(a\) and use the positive semidefinite matrix with entries \(T_{bcaa}\):
\[
\sum_bT_{abaa}
\le\left(T_{aaaa}\sum_{b,c}T_{bcaa}\right)^{1/2}.
\]
Summing over \(a\) proves \(m_3\le\sqrt{m_4m_2}\). Thus
\[
\boxed{m_2^3\le m_4m_0^2,\qquad m_3^3\le m_4^2m_0.}
\tag{BC10}
\]
If \(m_2=0\), these follow directly, since \(m_3\le m_2\) by nonnegativity. Otherwise square the first inequality in BC9, insert the second, and divide by \(m_2\). The second conclusion then follows by cubing \(m_3^2\le m_4m_2\) and taking a square root.

When \(m_0=1\), BC10 is exactly BC2 and its three-mark variant. The exponent \(1/3\) in \(m_2\le m_4^{1/3}\) cannot be improved using only BC7: the tensor \(T_{abcd}=n^{-4}\), on \(n\) labels, satisfies BC7 and has \(m_2=n^{-1}\), \(m_4=n^{-3}\).

The same theorem holds for countable \(I\) when \(m_0<\infty\). Apply it to increasing finite subsets of indices and pass by nonnegative convergence in all four quantities. No cancellation, inversion or compactness of the matrices is needed in this extension.

## 3. Why the actual defect has the required block positivity

For a finite free ferromagnetic Ising graph and fixed sites \(z,t\), the original DSS theorem gives
\[
\operatorname{Cov}_{h}(\sigma_z,\sigma_t)
\le \operatorname{Cov}_{0}(\sigma_z,\sigma_t)
\quad\text{for every real field }h.
\tag{BC11}
\]
For an arbitrary real finitely supported vector \(f\), set \(h=sf\). The left side is analytic in \(s\) and has a global maximum at zero. Its second derivative there is
\[
\left.\frac{d^2}{ds^2}\operatorname{Cov}_{sf}(\sigma_z,\sigma_t)\right|_{s=0}
=\kappa_4(\sigma_z,\sigma_t,M_f,M_f)\le0.
\tag{BC12}
\]
Thus the matrix \((K_4(x,y,z,t))_{x,y}\) is positive semidefinite, for every fixed \(z,t\), including \(z=t\). This differentiates an individual spin covariance. It does not assert that the entire covariance matrix decreases in Loewner order under arbitrary signed fields.

Now partition \(\mathbb Z^3\) into a countable family of disjoint sets \((C_a)\), and use the nonnegative block sources
\[
M_a=\sum_{x\in C_a}w_N(x)\sigma_x.
\]
Define
\[
T_{abcd}
=-\frac{\kappa_4(M_a,M_b,M_c,M_d)}{\mathcal K_N}.
\tag{BC13}
\]
For each fixed \(c,d\), contracting BC12 against the nonnegative weights at the two fixed sites gives BC7. For a signed vector of block coefficients, its quadratic form is BC12 with \(M_f=\sum_a f_aM_a\). Permutation symmetry and entrywise nonnegativity follow from the corresponding properties of \(K_4\). Also
\[
\begin{split}
m_0&=1,\\
m_2&=\Pi_N(X_1,X_2\text{ lie in the same }C_a),\\
m_4&=\Pi_N(X_1,X_2,X_3,X_4\text{ lie in the same }C_a).
\end{split}
\tag{BC14}
\]
Consequently BC2 applies to every spatial partition and every fixed real \(N\).

For rigor in BC13, first use finite sources and finite free boxes in BC11–BC12. Pass finite source cumulants and their positive semidefinite forms to the prescribed free state. Then pass through the \(\ell^1\) Gaussian tails at this fixed \(N\), and finally through increasing finite collections of cells as in BC10. The uniform bound on spin cumulants controls all source limits. This order proves the statement directly in the actual law; it does not construct a scaling limit or change the current source law.

## 4. A relative-coordinate sum with diverging record heights

Put \(v_1=0\), \(v_i=x_i-x_1\) for \(i=2,3,4\), and
\[
\bar v=\frac14\sum_i v_i,\qquad
\mathcal R(v)=\sum_i|v_i-\bar v|^2
=\frac14\sum_{i<k}|v_i-v_k|^2.
\]
Define the positive relative-coordinate Gaussian sum
\[
A(N)=\sum_{v_2,v_3,v_4\in\mathbb Z^3}
K_4(0,v_2,v_3,v_4)e^{-\mathcal R(v)/(2N^2)}.
\tag{BC15}
\]
This is the same relative-coordinate reduction underlying the earlier MS theorem. It is finite and continuous for \(N>0\): indeed
\(\mathcal R(v)\ge\frac14\sum_{i=2}^4|v_i|^2\),
and \(K_4\le4\), so a fixed Gaussian dominates on every compact width interval. Its all-zero summand is 2.

Translation invariance and completion of the square give exactly
\[
\begin{split}
\mathcal K_N
&=\sum_v K_4(0,v)e^{-\mathcal R(v)/(2N^2)}\Theta_N(\bar v),\\
\Theta_N(b)&=\sum_{a\in\mathbb Z^3}e^{-2|a+b|^2/N^2}.
\end{split}
\tag{BC16}
\]
The Gaussian Fourier-series formula gives, uniformly in \(b\),
\[
\Theta_N(b)
=\left(\frac\pi2\right)^{3/2}N^3
\left[1+O(e^{-cN^2})\right].
\]
In particular, for fixed positive constants \(c_0,C_0\) and all sufficiently large real \(N\),
\[
c_0N^3A(N)\le\mathcal K_N\le C_0N^3A(N).
\tag{BC17}
\]
The Gaussian center factor and the relative-coordinate sum are not assumed independent.

From BC4 and BC17, after increasing a fixed lower width \(N_0\),
\[
A(N)\ge c\,\frac{N^{59/12}}{\log(2+N)},\qquad N\ge N_0.
\tag{BC18}
\]
The exponent is \(2(13/3)-3-3/4=59/12\). Only this lower bound is used; no limit of \(A(N)/N^{59/12}\) is asserted.

Fix \(0<\gamma<59/12\), and set \(F_\gamma(N)=A(N)/N^\gamma\). Then \(F_\gamma\) is continuous and tends to infinity. Choose levels \(b_j\to\infty\) strictly above \(F_\gamma(N_0)\), and let
\[
N_j=\inf\{N\ge N_0:F_\gamma(N)\ge b_j\}.
\]
Continuity and boundedness on compact intervals give \(N_j\to\infty\), \(F_\gamma(N_j)=b_j\), and the running-record inequality
\[
\boxed{\frac{A(r)}{A(N_j)}\le(r/N_j)^\gamma
\quad\text{for every }N_0\le r\le N_j.}
\tag{BC19}
\]
The selected widths are real. There is no assumption of regular variation, monotonicity of \(F_\gamma\), or integer-mesh interpolation. A density assertion for the entire record set is proved in §4.1 below.

Under \(\Pi_N\), the relative radius is
\[
U_N=\frac{\mathcal R(v)}{N^2}
=\frac1{4N^2}\sum_{i<k}|X_i-X_k|^2.
\]
For \(N=N_j\), \(0<\eta\le1\) and \(\eta N_j\ge N_0\), BC16–BC17 give
\[
\begin{split}
\Pi_{N_j}(U_{N_j}\le\eta^2)
&\le C\,\frac{\sum_{\mathcal R(v)\le\eta^2N_j^2}K_4(0,v)}{A(N_j)}\\
&\le C e^{1/2}\frac{A(\eta N_j)}{A(N_j)}
\le C e^{1/2}\eta^\gamma.
\end{split}
\tag{BC20}
\]
For the middle inequality, each term in the restricted sum has
\(e^{-\mathcal R(v)/(2(\eta N_j)^2)}\ge e^{-1/2}\).
For the first, the center factor is at most \(C_0N_j^3\), the remaining numerator exponential is at most one, and the denominator is at least \(c_0N_j^3A(N_j)\). This bounds the whole near-full-diagonal mass, rather than only showing some mass away from that diagonal.

### 4.1 The running-record set has positive lower logarithmic density

Set \(t_0=\log N_0\). The entire record set is
\[
\begin{split}
h(t)&=\log A(e^t)-\gamma t,&
H(t)&=\max_{t_0\le s\le t}h(s),\\
\mathcal E_\gamma
&=\{N\ge N_0:h(\log N)=H(\log N)\}.
\end{split}
\tag{BC28}
\]
It is closed, and BC19 holds at every \(N\in\mathcal E_\gamma\). All later uses of BC20 are consequently uniform over this set, once the stated lower physical-width condition holds. The previously constructed \(N_j\) are particular members.

The derivative of the relative sum exists by locally dominated Gaussian differentiation:
\[
\widehat q_N=\partial_{\log N}\log A(N)
=E_{\widehat\Pi_N}\frac{\mathcal R(v)}{N^2},
\]
where \(\widehat\Pi_N(v)\) is proportional to
\(K_4(0,v)e^{-\mathcal R(v)/(2N^2)}\).
The earlier MS12a proves
\(\widehat q_N-q_N=O(e^{-cN^2})\);
MS15 proves
\(0\le q_N\le9+|\eta_N|\), with
\(\int_{N_0}^\infty|\eta_N|\,dN/N<\infty\).
Together they give the credited bound
\[
0\le\widehat q_N\le9+\rho_N,\qquad
\rho_N\ge0,\quad
\int_{N_0}^\infty\rho_N\,\frac{dN}{N}<\infty.
\tag{BC29}
\]
This comparison explicitly retains the center factor in the actual law. In MS12a its relative density differs from one by an exponentially small uniform error; the rooted moment has a polynomial bound from \(A(N)\ge2\). Their product is still exponentially small. In MS15 the fixed-pair gradient response is nonnegative, and BC4 makes the normalized exponential source-flow error integrable. No new flow or sharper value than 9 is asserted here.

The function \(h\) is continuously differentiable and \(H\) is locally Lipschitz, hence locally absolutely continuous. The latter follows directly because a running maximum of a function with Lipschitz constant \(L\) on a compact interval has Lipschitz constant at most \(L\). Off the contact set \(\{h=H\}\), continuity and the previously attained strict maximum make \(H\) locally constant. At an interior contact point where both derivatives exist, \(H-h\ge0\) has a minimum zero, so \(H'=h'\). Since \(H\) is nondecreasing, these observations and BC29 give, almost everywhere,
\[
0\le H'(t)
\le(9-\gamma+\rho_{e^t})
\mathbf1_{\{e^t\in\mathcal E_\gamma\}}.
\tag{BC30}
\]
The possible initial endpoint and null set of nondifferentiability do not affect the integral.

From BC18,
\[
h(T)\ge(59/12-\gamma)T-\log T+O(1)
\quad(T\to\infty).
\]
Use \(H(T)\ge h(T)\) and integrate BC30:
\[
(59/12-\gamma)T-o(T)
\le H(T)-H(t_0)
\le(9-\gamma)
\int_{t_0}^T\mathbf1_{\{e^t\in\mathcal E_\gamma\}}\,dt+O(1).
\]
Division by \(T-t_0\) proves BC1a, with the precise convention
\[
\underline d_{\log}(\mathcal E_\gamma)
=\liminf_{T\to\infty}
\frac1{T-t_0}\int_{t_0}^T
\mathbf1_{\{e^t\in\mathcal E_\gamma\}}\,dt.
\tag{BC31}
\]
Thus the positive density is proved from the credited derivative bound; it is not assumed in the record selection.

## 5. From the full diagonal to all pair diagonals

Fix \(0<\varepsilon<1/\sqrt{72}\). At each width \(N_j\), use the eight cubic partitions with side length \(4\varepsilon N_j\) and shifts
\[
\theta\in\{0,2\varepsilon N_j\}^3.
\tag{BC21}
\]
Every cube is half open in each coordinate; the cells are its lattice intersections. Two points at Euclidean distance at most \(\varepsilon N_j\) are in the same cell of at least one of these partitions. To see this coordinate by coordinate, an interval of length at most \(\varepsilon N_j\) cannot cross boundaries of both one-dimensional grids: their boundary sets are separated by \(2\varepsilon N_j\). The half-open convention assigns points on boundaries unambiguously, and the same strict separation of possible boundaries proves the claim there too. Choose a suitable shift in each coordinate.

If all four points occupy one cell in any of these partitions, each pair distance is at most \(4\sqrt3\varepsilon N_j\). Thus
\[
U_{N_j}\le\frac14\cdot6\cdot48\varepsilon^2=72\varepsilon^2.
\]
For all large enough \(j\), BC20 with \(\eta=\sqrt{72}\varepsilon\) therefore bounds the corresponding \(m_4\) by \(C_\gamma\varepsilon^\gamma\). BC2 gives
\[
\Pi_{N_j}(X_1,X_2\text{ occupy the same cell})
\le C_\gamma\varepsilon^{\gamma/3}
\tag{BC22}
\]
in each partition. A union bound over the eight partitions proves the same upper bound, with a changed constant, for
\(|X_1-X_2|\le\varepsilon N_j\).
Permutation symmetry and a union bound over the six pairs prove the subsequence version of BC1. Since BC19–BC20 hold at every \(N\in\mathcal E_\gamma\), the identical finite-width argument proves the uniform-set formulation BC1 as stated.

The finite-width proof actually holds whenever
\(\sqrt{72}\varepsilon N_j\ge N_0\).
BC1 keeps \(\varepsilon\) fixed before \(j\to\infty\), so it does not silently claim uniform control below the initial physical width.

## 6. A nonzero limit supported on four distinct points

Let
\[
\mu_N(du_1\cdots du_4)
=\prod_i g(u_i)\,\mathfrak T_N(du_1\cdots du_4).
\]
This is exactly the law of \((X_1/N,\ldots,X_4/N)\) under \(\Pi_N\). Along a further subsequence of the record widths, the credited Schwartz compactness gives \(\mathfrak T_{N_j}\to\mathfrak T\) on all Schwartz tests. BC5 gives tightness of \(\mu_{N_j}\); its weak limit is
\[
\mu=\prod_i g\,\mathfrak T,\qquad \mu(\mathbb R^{12})=1.
\tag{BC23}
\]
Indeed convergence against compact continuous tests follows by positivity and approximation by smooth compact tests; BC5 controls the tails. Equivalently, \(\prod_i g\) is a Schwartz test and its limiting integral is one.

Define the open set
\[
O_\varepsilon=\{(u_1,\ldots,u_4):\min_{i<k}|u_i-u_k|<\varepsilon\}.
\]
Use the **open-set** side of the portmanteau theorem and BC1:
\[
\mu(O_\varepsilon)
\le\liminf_j\mu_{N_j}(O_\varepsilon)
\le C_\gamma\varepsilon^{\gamma/3}.
\tag{BC24}
\]
It is essential here to use an open neighborhood, rather than reversing the closed-set inequality. Letting \(\varepsilon\downarrow0\) gives
\[
\boxed{
\mathfrak T\!\left(\bigcup_{1\le i<k\le4}\{u_i=u_k\}\right)=0,
\qquad
\mathfrak T(g^{\otimes4})=1.
}
\tag{BC25}
\]
First the collision set has zero \(\mu\)-mass by continuity from above. Since \(\prod_i g>0\) everywhere, this is equivalent to zero \(\mathfrak T\)-mass, by restricting to increasing compact cubes if necessary.

In particular there are four fixed nonzero nonnegative functions \(f_i\in C_c^\infty(\mathbb R^3)\), with pairwise disjoint supports, such that
\[
\boxed{
\mathfrak T(f_1\otimes f_2\otimes f_3\otimes f_4)>0.
}
\tag{BC26}
\]
For a direct construction, cover the set of four distinct points by countably many products of bounded open balls with rational centers and radii and pairwise disjoint closures. At least one product has positive \(\mathfrak T\)-mass, since \(\mu\) has total mass one there. Inner regularity yields a compact subset of that product with positive mass. Choose a nonnegative smooth function supported in each ball and equal to one on the corresponding compact projection. Their product has positive integral and their supports are pairwise disjoint.

For the actual variance-normalized spin probes
\[
\Phi_N(f)=V_N^{-1/2}\sum_x f(x/N)\sigma_x
\]
on the same subsequence, BC26 means
\[
\frac{-\kappa_4(\Phi_{N_j}(f_1),\Phi_{N_j}(f_2),
\Phi_{N_j}(f_3),\Phi_{N_j}(f_4))}{B_{N_j}}
\longrightarrow
\mathfrak T(f_1\otimes f_2\otimes f_3\otimes f_4)>0.
\tag{BC27}
\]
This is a fixed, completely separated spatial witness for the **normalized fourth defect**.

The credited SD compactness also preserves simultaneous continuum translation invariance, cubic lattice rotations/reflections, permutation symmetry and fixed-pair positivity. None of these properties alone identifies \(\mathfrak T\) with a spin-field fourth cumulant when \(B_{N_j}\to0\).

## 7. Exact scope, comparisons and remaining physical input

The earlier MS5–MS8 give a set of positive lower logarithmic density where a fixed fraction of mass lies away from the full diagonal. BC19 selects running-record widths, BC20 bounds the complete mass in shrinking neighborhoods of that diagonal, and BC28–BC31 prove positive lower logarithmic density of this stronger record set. The finite contraction BC10 then excludes every partial pair diagonal for an extracted kernel. The numerical density expression is inherited in form from the same growth and derivative bounds; its application to the record set, which controls every earlier relative scale, is the additional step. Positive density still does not guarantee intersection with an arbitrary previously prescribed subsequence.

The earlier CS25 gives a mesoscopic all-pair bound containing \(B_N^{-1}\) at fixed macroscopic radius. Its CS30–CS31 remove this problem under regular variation and a uniform positive Binder bound. The present record selection uses only BC4 and proves the stated macroscopic conclusion on selected widths, without either of those additional assumptions. It does not replace the complete-Taylor versions of that theorem.

If \(B_N\to0\) along the **entire** tail, the record widths also Gaussianize, and BC27 then supplies a separated first correction of the type described in SD22. If Gaussianization is known only on an arbitrary selected branch, this argument gives no intersection theorem with that branch. If \(B_{N_j}\) has a positive limiting value on the new subsequence, BC27 is an actual nonzero fourth cumulant there, but such a positive value has not been proved.

In particular the proof does not derive a lower bound on \(B_N\) from its own normalization. It does not transfer \(\Pi_N\) to an unconditioned or differently sourced current law, nor produce a limiting current process. Smoothness of the kernel off the diagonals, full Euclidean invariance, a fixed scaling dimension, uniqueness across scales, the original full field statement, and all-order special conformal covariance remain separate open requirements.

The most direct remaining question on this route is whether the now-separated normalized mass can be compared with an actual amplitude budget before division by \(B_N\). The finite positivity and growth selection proved here remove concentration on collision diagonals as an explanation for losing that normalized mass on at least one sequence, but do not rule out a vanishing scalar amplitude.

## 8. Review and source-reading record

The root author read the complete fixed MS manuscript and its main and targeted reviews; the exact adopted growth section of the source-flow manuscript; SD's source-envelope and kernel-compactness sections; and the stated CS comparison sections. MS9–MS16 was reread when deriving the record-set density assertion. The original DSS Corollary 1.3 was reopened directly. Own GHSC5–GHSC10 was reread directly. An independent agent was sent the finite algebra, scale proof and then the positive-density strengthening for hostile review before v2 was frozen. The subsequent independent review read all 429 lines of that frozen v2, reconstructed BC1–BC31 and found no mandatory mathematical repair. This collaboration and the exact source-reading boundaries are disclosed in the review. Version 1 remains an unchanged scratch checkpoint.

The reviewed v2 has SHA256 f1f5c58e1a902667d7ca58ba32808d8c2c4275c7efef36032d068c7c541c4eb8 and Git blob cba8f94574791df201608d7bb4ccde4b3052923f. Adoption changes only review/publication status and this provenance paragraph; the mathematics is unchanged. The [source audit](../input/fourth-separation-source-audit.md) and [exact source manifest](../input/fourth-separation-source-manifest.json) retain the frozen identities, source ranges and concurrent-main boundary.
