# 辅助场响应的独立复核

日期：2026-10-07。审阅对象：[`auxiliary-response.md`](auxiliary-response.md)。复核者：本 unit 的 `anisotropic_response` 子任务；先完成有限格点各向异性推导，再独立逐式检查辅助场稿。本复核没有读取其他 research unit。

## 审阅结论

原稿式 (5)–(15)、(17)–(18) 的系数、矩阵次序和符号正确。尤其是：

$$
\kappa_{\rm aux}(\bar F,Q_h,Q_k)
=\kappa_{\rm spin}(F,S_h,S_k)+\operatorname{Cov}_{\rm spin}(F,V_{hk}),
\tag{R1}
$$

$$
\operatorname{Cov}_{\rm aux}(\bar F,Q_{hk})
=\operatorname{Cov}_{\rm spin}(F,S_{hk}-V_{hk}),
\tag{R2}
$$

所以原稿式 (13) 的归一化三阶累积量组合完全正确。忽略 $Q_{hk}$ 的错误一般是依赖物理自旋观测量的协方差，并非一个仅影响真空能量的常数。

复核曾提出一处概念措辞修正，现已在原稿采纳：辅助参数 $b$ 可以影响所选算符代表元及重整化系数；必须与 $b$ 无关的是正确组合并包含接触项后的**物理混合关联函数与 Ward 响应**。仅要求所有中间“normalization”本身不依赖 $b$ 会过强。另外，$Q_b^{\rm phys}$ 对全部物理观测量的线性配对为零，并不意味着含其他 $Q_h$ 的裸高阶累积量为零；下文给出显式非零反例，且接触项精确抵消它。

## 1. 独立矩阵推导

采用原稿记号 $C=B^{-1}$、$\psi=C\phi$，并在求导时固定 $\phi$。于是

$$
\partial_kC=-CB_kC,\qquad
\partial_k\psi=-CB_k\psi.
$$

直接对

$$
Q_h=\frac12\psi^{\mathsf T}B_h\psi-\frac12\operatorname{tr}(CB_h)
$$

求导，得到

$$
\begin{aligned}
\partial_kQ_h={}&\frac12\big(\psi^{\mathsf T}B_{hk}\psi-\operatorname{tr}(CB_{hk})\big)\\
&-\frac12\psi^{\mathsf T}(B_hCB_k+B_kCB_h)\psi
+\frac12\operatorname{tr}(CB_hCB_k).
\end{aligned}
$$

此处不能把矩阵当成可交换数；标量二次型使两个互为转置的乘积相等，而迹的循环性只允许循环换位。

条件于 $\sigma$，写 $\psi=\sigma+\eta$，其中 $\eta\sim N(0,C)$。一阶得

$$
Q_h=S_h+\sigma^{\mathsf T}B_h\eta+
\frac12\big(\eta^{\mathsf T}B_h\eta-\operatorname{tr}(CB_h)\big).
$$

线性项与中心二次项的协方差为零，因为奇数阶中心 Gaussian 矩为零；两部分自身的交叉协方差分别是

$$
\sigma^{\mathsf T}B_hCB_k\sigma,
\qquad
\frac12\operatorname{tr}(CB_hCB_k).
$$

这给出原稿 $V_{hk}$。再对二阶插入逐项取条件均值，得到

$$
\mathbb E[Q_{hk}\mid\sigma]=S_{hk}-V_{hk}.
$$

由此有四条条件恒等式：

$$
\mathbb E[Q_h\mid\sigma]=S_h,\qquad
\mathbb E[Q_k\mid\sigma]=S_k,
$$

$$
\mathbb E[Q_hQ_k\mid\sigma]=S_hS_k+V_{hk},\qquad
\mathbb E[Q_{hk}\mid\sigma]=S_{hk}-V_{hk}.
\tag{R3}
$$

把每个 $\mathbb E_{\rm aux}[\bar F\,P(\phi)]$ 改写为联合期望 $\mathbb E[F(\sigma)P(\phi)]$，再使用 (R3)，可直接展开并验证 (R1)–(R2)。这一步不求导任何条件分布，因此没有隐含的参数依赖遗漏。

## 2. 不交换矩阵的严格反例

取三点链 $1$—$2$—$3$，物理耦合 $J_{12}=J_{23}=1$、辅助参数 $b=4$。令

$$
B=\begin{pmatrix}4&1&0\\1&4&1\\0&1&4\end{pmatrix},\qquad
C=\frac1{56}\begin{pmatrix}15&-4&1\\-4&16&-4\\1&-4&15\end{pmatrix},
$$

$$
B_h=H=\begin{pmatrix}0&1&0\\1&0&0\\0&0&0\end{pmatrix},\qquad
B_k=K=\begin{pmatrix}0&0&0\\0&0&1\\0&1&0\end{pmatrix},\qquad B_{hk}=0.
$$

$H,K$ 不交换，$HCK$ 与 $KCH$ 也不相等。$B$ 的顺序主子式为 $4,15,56$，故为正定。记

$$
X=\sigma_1\sigma_2,\qquad Y=\sigma_2\sigma_3,\qquad
F=XY=\sigma_1\sigma_3,\qquad m=\tanh1.
$$

零场三点链中的 $X,Y$ 独立，均值都为 $m$：映射 $(\sigma_1,X,Y)\leftrightarrow\sigma$ 为双射，且 Hamiltonian 仅依赖 $X+Y$。因此

$$
\kappa_{\rm spin}(F,X,Y)=(1-m^2)^2.
$$

直接矩阵乘法给出

$$
V_{hk}=\frac{11}{392}-\frac1{14}(X+Y)+\frac27XY.
$$

所以遗漏二阶辅助接触项的误差恰为

$$
\boxed{
\operatorname{Cov}(F,V_{hk})
=\frac17(1-m^2)(2m^2-m+2)>0.
}
\tag{R4}
$$

正性不需要数值代入：$|m|<1$，而 $2m^2-m+2$ 的判别式为 $-15$。这也证明该误差不是通过给 $Q_h$ 或 $Q_{hk}$ 加常数就能消去的真空项。加入 $\operatorname{Cov}(\bar F,Q_{hk})$ 后，误差精确归零。

## 3. 辅助 null score 的高阶含义

改变 $b$ 时需要包括 $e^{-bN/2}$ 的导数，得到

$$
Q_b^{\rm phys}=\frac12(\psi^{\mathsf T}\psi-\operatorname{tr}C)-\frac N2.
$$

因为每个自旋满足 $\sigma_x^2=1$，其条件均值逐配置为零。因此对任何物理 $F$

$$
\operatorname{Cov}_{\rm aux}(\bar F,Q_b^{\rm phys})=0.
$$

但是它并非作为辅助随机变量恒为零。在上一节的三点链上，取 $F=X$，用相同矩阵 $H$ 得到

$$
\boxed{
\kappa_{\rm aux}(\bar X,Q_b^{\rm phys},Q_h)
=\frac1{56}(1-m^2)(31-4m)>0.
}
\tag{R5}
$$

这里取 $B_b=I$、$B_{bh}=0$，由二阶导数公式定义 $Q_{bh}$，则

$$
\kappa_{\rm aux}(\bar X,Q_b^{\rm phys},Q_h)
+\operatorname{Cov}_{\rm aux}(\bar X,Q_{bh})=0.
\tag{R6}
$$

因此“辅助参数不影响物理响应”的准确高阶含义是包含导数接触项后的组合不变，不能把 null score 当作可从所有裸乘积中直接删除的算符。这个现象与原稿的二阶响应主结论一致。

## 4. 方差下界的独立检查

原稿式 (14) 是条件方差公式的直接结果。其附加项非负，因为

$$
\sigma^{\mathsf T}B_hCB_h\sigma=(B_h\sigma)^{\mathsf T}C(B_h\sigma)\ge0,
$$

$$
\operatorname{tr}(CB_hCB_h)
=\operatorname{tr}\big((C^{1/2}B_hC^{1/2})^2\big)\ge0.
$$

对于 $B_h\ne0$，第二项实际上严格为正。因此 Gaussian 扩充没有降低这类点态条件匹配 score 的方差。

原稿式 (16) 引用的键方差下界也可直接复核。把有限 $\mathbb Z^3$ 子图分成偶、奇两类顶点，并设

$$
A=\sum_{\{x,y\}\in E}u_{xy}\sigma_x\sigma_y.
$$

条件于奇顶点，自旋 $\sigma_x$（$x$ 偶）相互独立，且条件方差至少 $\operatorname{sech}^2(6\beta)$。所以

$$
\operatorname{Var}(A)\ge\operatorname{sech}^2(6\beta)
\sum_{x\ \rm even}\mathbb E\left[\left(\sum_{y\sim x}u_{xy}\sigma_y\right)^2\right].
$$

再条件于偶顶点，使用奇自旋的条件独立性及同样的方差下界，得到

$$
\operatorname{Var}(A)\ge\operatorname{sech}^4(6\beta)\sum_eu_e^2.
$$

此证明允许任意实系数 $u_e$，不要求同号。结合条件匹配方差不等式即可得到原稿式 (16)。但方差发散本身不排除分布紧性；原稿已保留这一正确区分。它也不否定通过分离插入、混合关联函数和接触项延拓定义应力响应的可能性。

### 新增式 (16a)–(16c) 的复核

原稿随后增加了对具体二次 score $Q_h$ 的严格非紧性证明。该加强也正确。条件于 $\sigma$，写 $\eta=C^{1/2}z$、$z\sim N(0,I)$，则 $Q_h$ 是

$$
q_0+\ell^{\mathsf T}z+\frac12z^{\mathsf T}Dz,
\qquad D=C^{1/2}B_hC^{1/2}.
$$

在实对称 $D$ 的正交特征基中逐坐标做 Gaussian 积分，其特征函数模为

$$
\det(I+t^2D^2)^{-1/4}
\exp\!\left[-\frac{t^2}{2}\ell^{\mathsf T}(I+t^2D^2)^{-1}\ell\right]
\le\det(I+t^2D^2)^{-1/4}.
$$

若系数有统一有限上界 $|u_e|\le L$，取固定正数 $M=6L/(b-6\beta)$，则

$$
\|D\|\le M,\qquad
\operatorname{tr}D^2\ge\frac{2\sum_eu_e^2}{(b+6\beta)^2}.
$$

第二个不等式也可从 $B_h=C^{-1/2}DC^{-1/2}$ 和 Frobenius 范数的双侧乘积界立即得到，不需要任何可交换性。由于 $u\mapsto\log(1+t^2u)$ 凹，其在 $[0,M^2]$ 上位于端点弦之上。于是对每个固定 $t\ne0$

$$
|\mathbb Ee^{itQ_h}|
\le\exp\!\left[-\frac{\log(1+t^2M^2)}{2M^2(b+6\beta)^2}\sum_eu_e^2\right].
$$

当 $\sum_eu_e^2\to\infty$ 时，任何确定性中心化后的特征函数模仍在每个非零 $t$ 处趋零。这与任何弱收敛子序列的极限特征函数在零点连续相矛盾，严格排除紧子序列。无限辅助模型中把 $C$ 限制到源边端点集合的主子矩阵，谱界由零延拓保持，故同一论证适用。此结论针对这个具体二次 score，并未从条件匹配方差下界推广到任意辅助算符。

## 5. 有限体积求导与固定网格极限

有限图上并非仅凭“各个时点矩有限”就能交换求导与积分；这里存在一个简单的补足理由。在参数点的足够小闭邻域内，$B$ 的最小特征值和最大特征值均有统一正界。辅助密度的各阶局部参数导数被一个多项式乘以

$$
\exp(-c\lVert\phi\rVert^2+C\lVert\phi\rVert)
$$

支配。该函数在有限维空间可积，所以支配收敛足以支持一、二阶求导。任意有限自旋观测量 $F$ 的 $\bar F$ 都有界，且条件 logistic 公式确实不依赖 $J$ 或 $b$。

原稿 Neumann 估计 (18) 正确：邻接矩阵的 $n$ 次幂计数长度 $n$ 路径，绝对值至多 $6^n$，且在 $n<\operatorname{dist}(x,y)$ 时为零。求和给出所述几何衰减。

固定网格、固定有限源支集下，可以沿任意自旋测度局部收敛的体积子序列严格取辅助混合矩极限。理由是 $\phi=B\sigma+\zeta$，有界自旋和统一 Gaussian 矩界给出各坐标的统一 $L^p$ 界；$C$ 的指数衰减使 $\psi_x=\sum_yC_{xy}\phi_y$ 的截断尾在任意固定 $L^p$ 中统一趋零。有限截断部分由自旋有限维矩的收敛控制，再去掉截断即可。

这一论证不允许直接把固定支集改为随 $a\downarrow0$ 增长的 $O(a^{-3})$ 个源点，也不构造无限维 Lebesgue 密度。原稿将网格变化的求和列为另需统一估计，范围划分正确。

## 6. 可复现核验

脚本为 [`../check/auxiliary_response_wick.py`](../check/auxiliary_response_wick.py)。运行：

```bash
uv run research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/check/auxiliary_response_wick.py
```

脚本仅使用 Python 标准库和 `Fraction`，并独立通过 Gaussian 单项式配对递归计算四阶矩，而不是调用正在核验的二次型协方差公式。它检查：

- 上述不交换矩阵的逆矩阵、所有 $8$ 个自旋配置的一阶条件公式。
- $B_{hk}=0$ 与 $B_{hk}=H+2K$ 两种情形，共 $16$ 个二阶条件核验。
- 原稿式 (13) 的完整归一化累积量抵消，作为形式变量 $m$ 的精确多项式恒等式。
- (R4) 的遗漏接触项误差、(R5) 的非零 null-score 高阶配对，以及 (R6) 的抵消。
- $b$ 的二阶条件响应为零，但 $Q_b^{\rm phys}$ 的条件方差严格为正。

实际执行结果：**全部精确断言通过**。对选定的实际 Ising 点，只需把形式变量取为 $m=\tanh1$；脚本从未用有理近似替代这个物理值。输出副本存于 [`../check/auxiliary_response_wick.json`](../check/auxiliary_response_wick.json)。

本复核确认有限模型代数桥的正确性，没有据此承认原稿尚未证明的连续应力、局部 Ward 余项消失、临界缩放或共形性。
