# 待独审提案：固定 lacunary 核与全尺度行尾

第十一批仅保存为可接续的作者推导。作者 observation11；root 全文读取以保存上下文，未作完整非作者认证。**以下作者声称的反例尚未列入已采用结论；未来引用为证明前，须先完成独立复核。** 它没有构造题面 Ising 模型或其高阶相关函数。相关正式边界见 [PL](plane-susceptibility-lower-bound.md) 与 [RC](regular-scale-cubic-source.md)。

以下逐字保留原提案内容，原始 SHA-256 为 0b47412e6cb8d0ae15ab504d3b5f498fe25fdf82a3115741661ce8c6b6a3ef14。

---

# Scratch: one fixed positive covariance kernel with a nonvanishing row-value tail

2026-10-07 UTC. observation11. Saved at parent request as a continuation record. **Not adopted as an Ising theorem and not added to the batch mathematical mains.** No actual higher Ising correlation functions are constructed. This is a counterexample to deriving the all-scale row-value-tail input MC21 from the currently listed two-point premises alone.

## 1. A single fixed kernel

For m=1,2,... put
\[
a_m=2^{-2^m},\qquad R_m=a_m^{-3},\qquad
N_m=a_m^{-7/2},\qquad Z=1+\sum_{m\ge1}a_m.
\]
All R_m and N_m are integers. We have a_{m+1}=a_m^2, 1<Z<2, and
R_m/N_m=a_m^{1/2}\to0.
Define once and for all
\[
q(k)=\frac{(1+k)^{-3/2}+
 \sum_{m\ge1}a_m(1+k)^{-1}e^{-k/R_m}}{Z},
\quad k=0,1,\ldots,
\qquad G(x)=q(|x|_1)\quad(x\in\mathbb Z^3).
\]
There is no dependence of this kernel on the observation scale N; the sequence N_m selects bad scales of this one kernel.

The series is uniformly dominated by (\sum a_m)/(1+k). Hence q(0)=1, q is nonincreasing, and q(k)<=1/(1+k). Since |x|_infty<=|x|_1, the exact MMS comparison q(|x|_1)<=G(x)<=q(|x|_infty) holds. The lower side is an equality. Also q(k)>=Z^{-1}(1+k)^{-3/2}.

This is a completely monotone sequence and a positive semidefinite 3D covariance kernel. Each summand has a positive Laplace representation: (1+k)^(-p) is a Gamma(p) mixture of exp(-tk), and multiplication by exp(-k/R_m) translates the Laplace parameter. For each t>0, exp(-t|x|_1) is the product of three positive-definite one-dimensional geometric covariances. Its Fourier density in each coordinate is (1-r^2)/(1-2r cos(theta)+r^2)>=0, r=e^{-t}. Products and normalized positive mixtures preserve positivity.

These properties do not identify G with the critical nearest-neighbor Ising covariance.

## 2. Uniform scalar envelopes

Write H_n=sum_{k=0}^n(k+2)q(k) and chi_n=sum_{|x|_infty<=n}G(x). Uniform elementary sums give, with constants independent of n and of the summation index,
\[
H_n\asymp (n+1)^{1/2}+\sum_l a_l\min(n+1,R_l),
\tag{L1}
\]
\[
\chi_n\asymp (n+1)^{3/2}
 +\sum_l a_l\min((n+1)^2,R_l^2).
\tag{L2}
\]
The harmless Z^{-1} is absorbed. For L1, (k+2)/(k+1) lies between one and two, and sum_{k<=n}exp(-k/R) is comparable to min(n+1,R). For L2, the three-dimensional shell count and MMS compare chi_n to sum(k+1)^2q(k). Then sum_{k<=n}(k+1)exp(-k/R) is comparable to min((n+1)^2,R^2). The l1/linfty fixed-factor enlargement is harmless by monotonicity, with one uniform constant.

It follows that:
- IR: chi_n<=C(n+1)^2 and G(x)<=C/(1+|x|).
- Strict bulk refinement: chi_n/n^(4/3)>=c n^(1/6)->infinity.
- Critical bubble lower growth: sum_{|x|<=n}G(x)^2>=c log(2+n), from the base (1+|x|_1)^(-3/2) term.
- Sliding IR: for L>=K>=1,
  chi_L/L^2<=C chi_K/K^2.
  Indeed L2 divided by n^2 is uniformly comparable to
  n^(-1/2)+sum_l a_l min(1,(R_l/n)^2), a nonincreasing function of n.
- DCP1.13's scalar form: q(n)>=c/[chi_4n+nH_4n].
  To check the direction, multiply: q(n)*nH_4n >= c n^(-3/2)*n*sqrt(n)>=c.
  Hence q(n)[chi_4n+nH_4n]>=c uniformly. No upper bound on that product is needed.
- The new plane balance H_n>=c sqrt(n) holds automatically.

Thus the kernel obeys all the scalar conditions used in PL, including the additional susceptibility/sliding/bubble inputs considered for a possible all-scale upgrade.

## 3. Plane mass at the selected bad scales

Use a_m=a for readability. Since a_{m+1}=a^2,
\[
\sum_{l<m}a_lR_l=\sum_{l<m}a_l^{-2}=O(a^{-1}),
\qquad
\sum_{l>m}a_l=O(a^2).
\]
At N_m=a^{-7/2}, all l<=m have R_l<N_m, whereas all l>m have R_l>N_m. Consequently L1 gives
\[
H_{N_m}\asymp
 a^{-7/4}+a^{-2}+O(a^{-1})+O(a^{-3/2})
\asymp a^{-2}.
\tag{L3}
\]
The same comparison holds at cN_m for every fixed c>0, with constants allowed to depend on c. For large m the m-th range R_m remains much smaller than cN_m, and the next range R_{m+1}=a^{-6} remains much larger.

Fix any nonzero nonnegative smooth plane window rho. Its fixed positive-patch Rayleigh argument and plane row Schur bound give for this kernel
\[
c_\rho H_{\lfloor c_\rho N\rfloor}
 \le \lambda_N
 \le C_\rho H_{\lceil C_\rho N\rceil}.
\]
Here lambda_N is precisely the weighted covariance matrix norm used in SO/MC/PL. The lower proof is PL10-11; the upper uses the compact support diameter and the plane shell upper bound. Hence
\[
\lambda_{N_m}\asymp_\rho a_m^{-2}.
\tag{L4}
\]

Choose i_m nearest to N_m times a point inside a fixed positive patch of rho. The plane annulus
\[
A_m=\{j:R_m<=|j-i_m|_1<=2R_m\}
\]
lies in that patch for large m, since R_m/N_m->0. It has at least cR_m^2 vertices with rho_j>=rho_0>0. For j in A_m, the m-th summand gives
\[
G((0,i_m-j))\ge
\frac{a_m e^{-2}}{Z(1+2R_m)}
\ge c a_m/R_m=c a_m^4.
\tag{L5}
\]
For MC's covariance density k_N(i,j)=N^2G((0,i-j))/lambda_N and cell weights mu_{N,j}=rho_j/N^2, L4-L5 imply
\[
\inf_{j\in A_m}k_{N_m}(i_m,j)
\ge c_\rho a_m^{-1}\longrightarrow\infty,
\tag{L6}
\]
while
\[
\sum_{j\in A_m}\mu_{N_m,j}k_{N_m}(i_m,j)
=\lambda_{N_m}^{-1}\sum_{j\in A_m}\rho_jG((0,i_m-j))
\ge c_\rho\frac{a_mR_m}{a_m^{-2}}
=c_\rho>0.
\tag{L7}
\]
Thus for every fixed M, all sufficiently large m have
\[
\sum_j\mu_{N_m,j}k_{N_m}(i_m,j)
\,1_{\{k_{N_m}(i_m,j)>M\}}\ge c_\rho.
\]
The all-scale row-value-tail criterion MC21 fails for this one fixed kernel.

The row sums themselves remain uniformly bounded: the plane upper bound is O(H_{CN}), and the positive-patch norm is bounded below by H_{cN}, with fixed-factor H comparisons following q monotonicity. It is uniform integrability of their kernel values that fails.

## 4. Scope and compatibility with a selected-scale repair

The bad annulus has physical radius R_m/N_m=a_m^(1/2)->0; its area in cell measure is O(a_m), while its covariance density is at least order a_m^{-1}. The integrated row mass remains positive. This is the precise concentration that a uniform absolute row bound does not exclude.

The example is a positive covariance kernel with the indicated two-point inequalities. It has no claimed Ising four- or six-point functions, no claim to satisfy the full current identities, and no implication against a future theorem for the actual critical model. It only proves that MC21 needs information beyond these two-point premises if it is to hold on every scale.

It is compatible with root's proposed selected-record-scale repair. Near N=R_m the normalized H_N/sqrt(N) is large and growing, whereas the bad scales N_m occur later on the long integrated-mass plateau. Selecting suitable record scales can avoid the N_m while an all-scale assertion must include them.

This scratch proof is analytic; no new checker was written. Its ingredients are the same elementary Gamma mixture and shell sums as the simple PL comparison kernel, with an explicit lacunary superposition. If reused in a future mathematical main, it still needs an independent full review.

