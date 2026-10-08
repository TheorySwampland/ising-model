# 星形 DLR 约化的第二次独立复核

日期：2026-10-09。复核者：deformation 分支。被审主稿：[virial-transfer.md](virial-transfer.md)，完整读取，重点复核第 2–4 节的代数与 matching 含义，并检查第 5 节是否遗漏涂抹接触。没有重跑已有有限枚举。结论：显示的恒等式及带明确假设的有限星形排除通过；没有发现把单点 DLR 接触误删成逐配置恒等零的步骤。

## 1. 六个表示与四个条件残差

对轴向两自旋，反射奇部分只有 $d_i$；$p_id_i=-d_i$、$s_id_i=0$，所以轴向额外因子不遗漏新独立项。每个横向反射偶代数的基为 $1,p_j,s_j$。横向交换对称与全局自旋偶性恰好留下四个带中心自旋的 $A_\ell$ 和两个无中心自旋的 $B_r$，得到六个 multiplet。普通 translation quotient 中，$A_0,B_0$ 的明确 bilinear primitive 正确；另外四族的不同 Walsh 支持/平移轨道不会因恒等式 $\sigma^2=1$ 再相消。

条件投影的第一列足以检查整个结论。$d_i\ne0$ 时 $s_i=0$。一个横向对齐、另一个反对齐给 $\alpha-\gamma=\tanh(2\beta)/2$；两个同向对齐给 $\alpha+\gamma=\tanh(4\beta)/4$。因此

$$
P_0A_0=\alpha B_0+\gamma B_1,\qquad
\gamma=-\frac{t^3}{4(1+t^2)}\ne0\quad(t=\tanh2\beta>0).
$$

乘以 $p_j+p_k$、$p_jp_k$ 或 $s_js_k$ 的矩阵运算分别给主稿其余三列。解出 $B_1$ 后，$\alpha/\gamma=-(2+t^2)/t^2$ 产生 (3.7) 的所有系数。四个 $E_\ell$ 的含中心 Walsh 部分分别是独立的 $A_\ell$，而 $P_0$ 限制到 $\operatorname{span}(A_0,B_0)$ 的行列式为 $-\gamma$。直和结论因此成立，不需要把条件 kernel 当成普通代数理想。

主稿关于理想的警告也必不可少：$\sigma_0-m_0$ 在有限温度的每个配置上非零，可被另一个局部函数乘成 1。因此合法对象是线性 kernel 及其“外因子不依赖中心自旋”的配对规则，而不是商去一个普通理想。

## 2. 没有遗漏接触

对 $E_x=(\sigma_x-m_x)g_x$，只要外插入 $F$ 不含中心自旋，$\langle E_xF\rangle=0$ 精确成立。这不意味着对任意乘积仍为零。写各涂抹为 $F_{r,x}+\sigma_x\delta_{r,x}$，条件平均为

$$
\mathbb E[(\sigma_x-m_x)\sigma_x^k\mid\sigma_{\ne x}]
=\begin{cases}0,&k\text{ 偶},\\1-m_x^2,&k\text{ 奇}.\end{cases}
$$

这独立重建了 (5.11)；所有奇数重叠接触均保留。维数二插入的求和权 $a$ 与 $O(a^{-3})$ 个中心、每个单接触 $a^{3-\Delta}$ 相乘，正好为 $a^{1-\Delta}$。固定高阶接触更小。这里不需要 $q_x$ 的反向除法，也不要求原始残差随机场紧。

对 derivative 部分，分部求和后权重为 $a[h(ax)-h(a(x-z))]=O(a^2)$ 且权重总和精确零，故 bilinear primitive 可以中心化。Lebowitz 上界给固定 offset 的 primitive 协方差至多两项 shifted $G$ 乘积；$2uv\le u^2+v^2$ 得方差 $O(a\mathcal B(C/a))$。严格幂上界 $q>1$ 或更弱 $\mathcal B(R)=o(R)$ 足以消去它，但红外阈值 $q=1$ 本身不足。主稿保留了这项未证输入。

## 3. Meneses 探针的实际适用范围

本次独立打开并读取了 [Meneses et al. 的 arXiv PDF](https://arxiv.org/pdf/1802.02319)，封面明确为 v5（2021-01-16）。核对范围是 Eq. (1.5)、§2.2 的 Eq. (2.1)、§2.3 的 matching 假设、§3 的测量中心范围，以及 Appendix B 的 (B.3)–(B.4)；没有把论文的数值结论作为严格输入。

原始 probe 使用未除以 $2a$ 的中心差分，因此确为 $\sigma_0d_i\sum_\nu d_\nu^2=8A_{0,i}-2A_{1,i}$。原模拟的测量中心位于 $1\le x_3\le L-2$，故均有六个最近邻；边界自旋可以固定或自由，中心条件律仍是主稿的 $\tanh\beta\sum_{y\sim x}\sigma_y$。沿周期方向平均后，DLR residual 的一点评均为零，式 (4.7) 在该实际布局可用。

独立检查 (4.6)：把 $\overline{d_is_j}$ 的四个 bilinear 项按周期 $i$ 方向移位，前一对成为 $\overline{L_{ij}}$，后一对成为 $-\tau_{-e_j}\overline{L_{ij}}$。因此剩余是真正的横向差分，沿 $i$ 一方向积分没有把它删除。这与数值一点评不为零相容。

论文已经知道连续候选的 EOM 冗余，同时其 lattice matching 仍假定非导数向量的系数非零。本次精确 DLR 关系提供的是额外的有限格点约束；它不否定 Appendix B 关于“非逐配置总格点导数”的证明。

## 4. 条件 matching 结论应怎样表述

如果 matching 是一个尊重线性恒等式、把格点平移差送入连续导数，并把单点 DLR residual 送入接触类的映射，那么对主稿整个星形 sector，

$$
[V]_{\text{continuous derivative/contact quotient}}=0.
$$

在这种受控 scheme 中，它对独立 non-descendant virial 类的系数确实为零；“原始 probe 不是逐配置总导数”不能提供非零 overlap。该逻辑不要求 matching 映射是单射，但必须真实存在并满足所列兼容性。若导数 primitive 的极限或反项没有被控制，不能仅凭文字 operator expansion 宣称这个 scheme 已建立。

因此这项结果可作为具体探针盲点与未来 matching 必须保持的精确约束，不是整个模型无 virial 的证明。支持增长、无界混合系数、或星形之外的余项仍未被分类；更没有由这项有限 sector 结论获得完整应力/迹 Ward 身份。
