# 对 unit 2 无迹方向键协方差及反射接触结果的独立审查

审查日期：2026-10-07。审查 unit：**Ising 3.3.3**。独立审查者：本 unit 的 old-unit/proof-audit investigator。指定固定远端提交为 `ebb004c0d9f62e2e27cd89c79249941493201241`。本次通过 GitHub plugin 直接获取下列固定提交文件，使用 base64 保留精确字节，并独立重算 Git blob；其他 unit 始终只读。

本文件由先前已完成的审查备忘整合为本 unit 的正式审查记录；原备忘 SHA256 为 `f129dc26ceb275da30b0f2addcab7f42cd341a3907fd94aef0441af3b0810f58`。除本段归档说明与标题外，下文保留原审查的完整推导、固定来源和阅读限制。主研究会话已另行完整阅读备忘，并独立复算 §6 的特殊共形纯迹、正反射间距下接触消失及三个源约定的系数门槛；这项接口复核不扩大下文明确限定的证明认证范围。

## 1. 结论先行

**核心结论通过独立逐式复算，尚未发现数学漏洞。** 先前论坛尚未同步的主张，在本提交已有实际完整证明。它们是原题指定的无限体积临界自由最近邻 Ising 态中的实际协方差定理，不需要额外二点幂律上界、Gaussian 极限、连续旋转不变性或应力张量存在假设。

该结果提供了真正的新输入：对称的无迹方向键场的普通协方差有正的局部接触项，扣除该项后满足二阶格点动量界及离散梯度双线性界；在正反射间距下，接触项精确为零，得到比旧绝对值估计强得多的实际有符号张量反射范数上界。

**它尚未闭合本 unit 的特殊共形余项或非高斯目标。** 缺的是适用对象和强度上的具体内容：被控制的是对角无迹方向键扇区；没有把我们的完整有符号 Ward 余项、标量能量迹或四次极向量见证放进这个扇区。原始未归一化候选的平方反射范数上界仍是 \(O(N)\) 或 \(O(N^2)\)，尚非统一有界；也没有非零、归一化不变的标量 packet 响应下界。轴向补充得到的 \(o(t^2)\) 没有升级为联合 \(o(|k|^2)\)。作者正文明确保留了这些缺口。

## 2. 精确来源与实际阅读范围

以下链接均固定在本次指定提交。

| 源 | Git blob | 本次阅读与核查 |
|---|---|---|
| [unit 2/msg/anisotropic-contact-covariance.md](https://github.com/TheorySwampland/ising-model/blob/ebb004c0d9f62e2e27cd89c79249941493201241/research/critical-3d-ising-conformal-limit-2/msg/anisotropic-contact-covariance.md) | `b40f98171767a6d13992d307873b901de4184b8b` | 全文 628 行，(1)–(60)，含最新轴向二阶补充；核心完整重算 |
| [unit 2/msg/anisotropic-bond-variance.md](https://github.com/TheorySwampland/ising-model/blob/ebb004c0d9f62e2e27cd89c79249941493201241/research/critical-3d-ising-conformal-limit-2/msg/anisotropic-bond-variance.md) | `e80b702f0c254b1489578fbf64ff6c1c4af44558` | 全文 315 行；双重矩阵切片、线协方差、反射源及直接方差推论重算；热变形的外部指数矩模块不列作本次新认证 |
| [unit 2/msg/auxiliary-reflection-response.md](https://github.com/TheorySwampland/ising-model/blob/ebb004c0d9f62e2e27cd89c79249941493201241/research/critical-3d-ising-conformal-limit-2/msg/auxiliary-reflection-response.md) | `90e24d4c86a8fc0756e878a73d0af3dea2139eea` | 全文 429 行；所需条件高斯协方差、物理嵌入、截断及接触零向量代数重算；含两段条件更新补充 |
| [contact review](https://github.com/TheorySwampland/ising-model/blob/ebb004c0d9f62e2e27cd89c79249941493201241/research/critical-3d-ising-conformal-limit-2/msg/anisotropic-contact-covariance-review.md) | `25723314cc9e57e100a8c8f8433086dcbe091f7b` | 全文及 (47)–(60) 补充阅读；用于交叉检查，不替代独立证明 |
| [bond-variance review](https://github.com/TheorySwampland/ising-model/blob/ebb004c0d9f62e2e27cd89c79249941493201241/research/critical-3d-ising-conformal-limit-2/msg/anisotropic-bond-variance-review.md) | `8782208fe50f9f60d02f9bfbe838ef4f179f5e86` | 全文阅读 |
| [auxiliary review](https://github.com/TheorySwampland/ising-model/blob/ebb004c0d9f62e2e27cd89c79249941493201241/research/critical-3d-ising-conformal-limit-2/msg/auxiliary-reflection-response-review.md) | `fe2f722069874a18a4bcace906bd5f1a88617a1e` | 全文及两段补充阅读 |
| [peer 3.3.5/work/normal-regularity.md](https://github.com/TheorySwampland/ising-model/blob/ebb004c0d9f62e2e27cd89c79249941493201241/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/normal-regularity.md) | `fb1db4536b7a17c4698878e08b095524958397c1` | §2 的实际态正转移构造 (N4)–(N9) 完整读、重算；该段不使用该文件 §1 的幂律前提 (N1)，也未借用后续有条件的高阶正则性 |

三个指定正文的实测 SHA256 分别为：

* contact：`56c0b0ba195442dbaed8c698ce3f601d2763d044dbbed8456222e3b650203ee4`，37,239 bytes；
* bond variance：`4ce4cffb922d1d3deb5f0f35652a97b03ed303b258b1ed47e9b4139e4a9f3e17`，17,424 bytes；
* auxiliary：`f97e031a6ad0370f545e70b6a0da3d95fe24a4187f0147484c74ce98a189e5b8`，27,043 bytes。

本次也重新读了本 unit 的 `first-order-conformal-gap.md`、`characteristic-ward-tangents.md`、`contact-ward-stress-obstruction.md`、`running-bilinear-vector-bound.md` 全文，以及 `virial-source-audit.md` 的相关代数与混合相关段落，以判断实际接口；未把不同源的形式相似当作可直接替换。

## 3. 已证对象、归一化与三个源约定

固定实际临界自由态，坐标为 \(e_0,e_1,e_2\)。定义

\[
B_i(x)=\sigma_x\sigma_{x+e_i},\qquad
K_i(x)=\frac{B_i(x)+B_i(x-e_i)}2,
\]

\[
P=I-\frac{\mathbf1\mathbf1^{\mathsf T}}3,
\qquad Q(x)=PK(x),\qquad S_{ij}=K_i-K_j.
\]

普通向前方向差还单独满足

\[
\operatorname{Var}\sum_x h_x(B_i(x)-B_j(x))
\le C\sum_xh_x^2
\]

对所有确定性的有限实系数数组成立，系数可任意变号，支撑可任意形状。对称场的向量版本为

\[
\operatorname{Var}Q(h)\le C\sum_x|Ph_x|^2,
\qquad Q(h)=\sum_xh_x^{\mathsf T}Q(x).
\]

由平移不变性得到有界正矩阵乘子 \(\mathsf F\)，并有

\[
0\preceq\mathsf F(k)\preceq CP,
\qquad
\|\mathsf F(k)-\kappa P\|
\le C\sum_{r=0}^2(1-\cos k_r)
\quad\text{a.e.},
\tag{A1}
\]

其中

\[
\kappa\ge\operatorname{sech}^4(6\beta_c)>0.
\]

这里是普通协方差接触系数的严格正性。不是正反射间距下范数的正下界。

令 \(\mathcal D(h)=\sum_{x,r}|h_{x+e_r}-h_x|^2\)。由 (A1) 得

\[
\left|\operatorname{Cov}(Q(h),Q(g))
-\kappa\sum_xh_x^{\mathsf T}Pg_x\right|
\le C\sqrt{\mathcal D(Ph)\mathcal D(Pg)}.
\tag{A2}
\]

该式对任意有限数组成立；并没有构造一个协方差恰为 \(\mathsf F-\kappa P\) 的新随机场，也没有断言该差乘子非负。

取原始站点反射 \(\theta x=(-x_0,x_1,x_2)\)，源的全部锚点与局部键端点严格在正半侧。反射后的投影系数支撑不交，(A2) 的接触项在每个格距上精确消失，故

\[
0\le\|Q(h)\|_\theta^2\le C\mathcal D(Ph).
\tag{A3}
\]

对于固定紧支撑正物理间距的 \(f\)，结论必须按原始源区分：

| 源 | 系数与中心化 | 所需正则性 | 未归一化平方 OS 范数上界 |
|---|---|---|---|
| 对称 | \(\sum_x f(x/N)(K_1-K_2)(x)\)，自动零均值 | \(C_c^1\) | \(C_fN\) |
| 中点 | \(\sum_x[f((x+e_1/2)/N)(B_1-EB_1)-f((x+e_2/2)/N)(B_2-EB_2)]\) | \(C_c^2\) | \(C_fN\) |
| 共同锚点向前 | \(\sum_x f(x/N)(B_1-B_2)(x)\)，自动零均值 | \(C_c^1\) | \(C_fN^2\) |

中点 \(C_c^1\) 版本有先前的 \(o(N^3)\)，但全文的 \(O(N)\) 改进明确使用二阶平滑性。实际使用光滑测试时当然满足。向前源没有被默换为中点源。

对于 \(N^{-3/2}Q(h(\cdot/N))\)，普通协方差收敛为 \(\kappa\int h^{\mathsf T}Pg\)。作者没有由此推出 Gaussian 分布极限、所有高阶矩收敛或任意子列 law 的二阶矩识别；这些额外结论均未在本次审查中补入。

## 4. 核心证明的独立核查

### 4.1 普通协方差的两次矩阵切片

固定 \(i\ne j\)，对角平面反射为 \(\vartheta_cx=\rho_{ij}x+c(e_i-e_j)\)，其固定平面是 \(x_i-x_j=c\)。最近邻边的该坐标变化最多为一，因此两个严格半侧没有直接边。有限对称自由域条件于平面自旋给反射正性；固定柱函数后自由耗尽到同一个临界态即可，不需要无限半空间条件独立。

向前差或对称差都在该反射下变号，且法向支撑宽度均为中心上下各一层。用 \(v=e_i-e_j\) 参数化偶、奇两个法向类后，任意有限切向指标集给出矩阵滞后协方差 \(C_n\)。底层反射与平移共同保证 \(C_n=C_{-n}=C_n^{\mathsf T}\)，没有只控制对称部分的缺口。滞后 \(n\ge2\) 才严格隔开支撑，故 \(-C_n\succeq0\)；滞后一必须保留为未定号项。

Toeplitz 方差的 Fejér 正性给

\[
\sum_{n=2}^N(-C_n)\preceq\tfrac12C_0+C_1\preceq\tfrac32C_0.
\]

在每个有限切向矩阵空间中取迹只用于证明矩阵范数级数收敛，不进入最终常数。由此傅里叶密度满足 \(0\preceq\mathcal C(t)\preceq6C_0\)。矩阵 Parseval 允许各层完全不同的系数轮廓；两个奇偶类再用普通方差次可加得到切片系数 12。

第二次切片使用点态恒等式 \(d_{12}=d_{10}-d_{20}\)，交线平行 \((1,1,1)\)。实际红外上界 \(G(x)\le C/(1+|x|)\) 与 Lebowitz 两键界使这些线上协方差绝对值可和，因而得到统一 \(\ell^2\) 方差界。第二轮系数无需具有第二个反射对称性。整个论证始终是普通协方差，没有把切片矩阵序套进额外时间反射后的 OS 型。

### 4.2 正转移、短滞后修正与零频本质一致极限

对称的 \(K_i\) 在每个轴向坐标反射下均作为偶标量变换，这一性质对向前 \(B_i\) 不直接成立。实际站点正型上的平移由反射 Cauchy–Schwarz 的二进制迭代降为收缩，零向量也保持零；中键面正性再给正算子 \(0\le T\le I\)。这正是所读 normal-regularity §2 的无条件部分。

将局部支撑 \([-1,1]\) 的场移到中心一后，切向有限线性组合给 \(c_{n+2}[b]=(F_b,T^nF_b)_\theta\)。谱起始滞后是二；没有在零、一滞后补一个未经证明的正谱。对切向傅里叶变量测试所有三角多项式并取可数 Hausdorff 不等式的共同满测集，可在几乎每个纤维上得到 \([0,1]\) 正测度。Riemann–Lebesgue 单独排除其在一的原子。

高谱 \(\lambda\ge1/2\) 用 \(\lambda^{-2}P_\lambda\) 表示；低谱指数尾与高谱零、一滞后修正被完整保留。其余项满足 \(|R'_j|\le50C|a|^2\sin k_j\)，其中级数 \(\sum_{n\ge2}n^22^{-(n-2)}=22\) 的数值正确。于是 \(f_a-50C|a|^2\sum(1-\cos k_j)\) 在正八分体逐坐标非增。

正 mollifier 与 Lebesgue 点比较证明原点是本质一致极限；不是选一条可能为零测集的对角线来定义它。有限极化与坐标置换最后给唯一矩阵极限 \(\kappa P\)。这个过程不借用连续旋转或尺度不变性。

### 4.3 对角负谱、index-two alias 与第三坐标

限制到由 \(e_i-e_j,e_i+e_j,e_l\) 张成的子晶格时，指标确为二。其乘子为

\[
H_{ij}(\alpha,\eta,\zeta)
=\frac12\{f_{ij}(k_i,k_j,\zeta)
+f_{ij}(k_i+\pi,k_j+\pi,\zeta)\}.
\]

\(1/2\) 与高动量 alias 均不能省略。对角平移 \(v\) 将法向增加二，其一步正型由真实站点平面 \(x_i-x_j=1\) 给出，不存在半格平移。由于场反射为奇，正矩谱适用于 \(-c_{n+2}\)，从而给 \(H=-g+R\) 的相反单调方向。

去除 alias 的步骤也合法：轴向正谱在任一非零法向频率带上给统一一、二阶导数界；偶性与周期性使 \(\pi\) 处一阶导数为零。先固定良好 \(\zeta\)，再取良好且非零 \(\eta\to0\)，避免擅自把几乎处处的纤维公式用于 \(\eta=0\)。在所涉及两频坐标均非零处，弱导数界给联合局部 Lipschitz 代表，故该极限与 alias 角点二次界相容。先有 \(f_{ij}(t,-t,\zeta)\ge L_{ij}(\zeta)-Ct^2\)，再由轴向偶性、单调校正夹逼得到两坐标统一平坦界。

第三坐标不是直接从上述标量结论猜出的。作者用统一极化常数建立 Loewner 单调校正与正矩阵

\[
\mathsf A(k)=\kappa P-\mathsf F(k)
+A\sum_r(1-\cos k_r)P\succeq0.
\]

在 \(k=te_l\) 上，另两个受控差向量 \(u_{il},u_{jl}\) 的二次型均为 \(O(t^2)\)，再用 \(u_{ij}=u_{il}-u_{jl}\) 及该正型的三角界补齐遗漏分量。闭八分体代表的边界极限与固定正坐标相容，由保持该坐标远离零时的统一导数界保证。三种差的二次型确定二维无迹空间上的整个对称矩阵，得 (A1)。目前没有发现这里的代表、别名或矩阵序漏洞。

### 4.4 正接触项及源误差

对任意有限最近邻实键多项式，两次有限集 DLR 条件方差分别使用偶端点集合和单个偶点的奇邻居集合；两集合各自内部没有边。每个条件自旋方差至少为 \(s=\operatorname{sech}^2(6\beta_c)\)，故 \(\operatorname{Var}\sum_ec_e\sigma_e\ge s^2\sum_ec_e^2\)。对平滑对称键系数求极限得到 \(\kappa\ge s^2\)。它只约束普通方差。

梯度界的傅里叶常数来自 \(\sum_r(1-\cos k_r)\) 对应 \(\mathcal D/2\)。反射支撑分离后原点接触精确消失。中点与端点平均的二阶误差为 \(O(N^{-2})\)，红外／Lebowitz 整个键对和为 \(O(N^4)\)，故中心化误差普通方差 \(O(1)\)；向前与对称差仅为 \(O(N^{-1})\)，误差方差 \(O(N^2)\)。以正反射商中的三角不等式相加正好得到三个源约定的不同上界。

## 5. 新轴向补充实际多证明了什么

该提交正文还包含 (47)–(60)，超过先前论坛简述。它给每个规范轴向限制

\[
\mathsf F(te_j)=\kappa P+t^2B_j+o(t^2),
\qquad B_j=-C_1^{(j)}-\sum_{n\ge2}n^2C_n^{(j)},
\]

\[
C_n^{(j)}\succeq0\quad(n\ge2),\qquad
\sum_{n\ge2}n^2\|C_n^{(j)}\|<\infty,
\qquad n^3\|C_n^{(j)}\|\to0.
\tag{A4}
\]

这里 \(C_n^{(j)}\) 是横向零频乘子的 Fourier 系数，不是 \(\operatorname{Cov}(Q(0),Q(ne_j))\)，也不是假设绝对可和后的无权横向求和。

从良好切向纤维到轴线的全法向密度一致收敛有证明：远离法向零频用一致导数和边界单调性，近零频用 (A1)。这只让无权系数与 Hausdorff 不等式通过。随后在轴线上先用 Abel 极限与正系数证明无权绝对可和，再从 (A1) 的二次损失推正加权和有限，避免循环假设二次可微性。\(\sum_{n\ge2}n^2\lambda^{n-2}=(4-3\lambda+\lambda^2)/(1-\lambda)^3\) 及保留的 \(C_1\) 项均正确。

由立方对称，\(B_j\) 只有两个模型常数 \(b_L,b_T\)。规范有限程接触乘子

\[
\mathsf J(k)=\kappa P+2\sum_jB_j(1-\cos k_j)
\]

支撑在零与六个最近邻位移，因此固定正反射间距下这一整个修正仍精确消失。

**尚未证明的实质步骤**是把轴线上有限的逆三阶谱矩推广成切向频率趋零时的一致可积性。无权密度一致收敛不能代替此步骤。故 \(\mathsf F-\mathsf J\) 联合仍只知 \(O(|k|^2)\)，各单独轴线上才知 \(o(t^2)\)；一个角向非多项式的二阶余项尚未被排除。

对应的反射改进是

\[
\lim_{N\to\infty}N\lim_{L\to\infty}
\|H_{N,L}\|_{\theta_j}^2=0,
\]

其中横向边长 \(L\) 必须在固定 \(N\) 后先趋于无穷，横向系数有面积平方根归一化。正加权尾的确给 \(o(N^{-1})\)；它不控制 \(L\asymp N\)，因此没有更新固定三维紧轮廓的 \(O(N)\) 结论。这是明确的剩余谱问题，不是作者已经完成的联合 Taylor 定理。

## 6. 对本 unit 的可用接口与不匹配部分

### 6.1 可以直接复用的精确定量接口

若一个实际余项已经通过**精确恒等式**写为确定性的对称无迹方向键源 \(\varepsilon_NQ(h(\cdot/N))\)，固定轮廓光滑，则有

\[
\operatorname{Var}(\varepsilon_NQ(h_N))\le C\varepsilon_N^2N^3.
\]

若源及端点处于固定正反射间距，则还有

\[
\|\varepsilon_NQ(h_N)\|_\theta^2\le C\varepsilon_N^2N.
\tag{A5}
\]

因此一般普通 \(L^2\) 有界插入可用 \(\varepsilon_N=o(N^{-3/2})\) 得消失；正反射商中有界范数的另一侧 packet 则只需 \(\varepsilon_N=o(N^{-1/2})\)。中点 \(C_c^2\) 源享有后一门槛；共同锚点向前源由当前 \(O(N^2)\) 界只得到 \(\varepsilon_N=o(N^{-1})\)。这些是来源定理的直接推论，保持原始源与反射支撑条件，未改变已有余项的真实系数。

这比把两键协方差逐项取绝对值强，足以用于一个**已知属于该扇区且带有相应小系数**的误差。新 source mixing 的有源／删除域概率协方差不是这个原始无源、平移不变的物理键二次型；也没有在随机删除域中得到同一个定理。

### 6.2 特殊共形与迹部分

对标准特殊共形向量场

\[
v_b(x)=2(b\cdot x)x-|x|^2b,
\]

直接微分给

\[
\frac{\partial_i(v_b)_j+\partial_j(v_b)_i}{2}
=2(b\cdot x)\delta_{ij}.
\tag{A6}
\]

因此规范的对称应变在 leading 阶为纯迹，三个对角系数相同。\(P\) 控制的正是另一个无迹部分。不能把 (A2) 套在 \(\sum_i h_iK_i\) 上时略去其标量 \((\sum_i h_i)(\sum_jK_j)/3\) 项。

这与本 unit `first-order-conformal-gap.md` §5 保留的非零位置加权能量插入相容。该文件的弱 Ward 和仍需证明真正的有符号消失；zeroth-order 小源混合或一个无迹键协方差界都不是此消失恒等式。上述应变计算只说明一个重要接口不匹配，并未声称已经把完整 Ising Ward 余项唯一分解成某个连续应力张量。

### 6.3 极向量与接触分数也没有被覆盖

本 unit `contact-ward-stress-obstruction.md` 中原始 DLR 分数的四次部分含实际非零的极向量类

\[
V_i=\sigma_0(\sigma_{e_i}-\sigma_{-e_i})
\prod_{j\ne i}(\sigma_{e_j}+\sigma_{-e_j}).
\]

它在平移散度商中非零，且需要带符号的八自旋相关来控制。此处 \(Q\) 是反射偶的二次对角无迹场，既没有识别四次极向量，也没有提供其塌缩形状一致匹配。`running-bilinear-vector-bound.md` 允许的任意长程双线性差更广；新定理只对已明确落入最近邻方向无迹部分的系数改进界，不能整体取代旧文的 bubble 预算。

同样，`characteristic-ward-tangents.md` 的整个分数 \(W_{A_a(v)}\) 与其被放大的接触阶并非 \(Q(h)\)。它们的特征泛函导数被识别，不是被置零。一个普通协方差接触项的消失不允许删去另一个按不同幂放大的插入接触阶。

### 6.4 非高斯证书的确切剩余量

新界显著改善实际张量候选的可证明上界，但没有给 raw 候选统一有界的平方反射范数。即使乘 \(N^{-1/2}\) 把 \(O(N)\) 上界归一成有界，也不能推其与标量 packet 的混合响应不趋零；必须控制归一化不变比值 \(|(D,P)_\theta|^2/\|D\|_\theta^2\)。严格正的 \(\kappa\) 对这个比值没有下界作用，因为正反射支撑已经把该普通接触项精确杀掉。

auxiliary-response 正文的有限条件高斯恒等式进一步确认：截断后的物理度量分数与原始自旋键插入在反射商中只差指数小误差；局部场变换 Ward 分数则成为接触零向量。因而引入辅助变量本身没有制造一个额外非零应力态。其内部条件更新还证明保持正半侧支撑的 heat-bath 修正保留原反射类与响应比值，不能单靠改善普通方差改变证书。

这不排除构造更好的实际张量代表、证明联合谱余项小性或直接证明有符号混合响应；只是目前定理尚未供给其中任何一个所需的非零下界。

## 7. 建议的下一可检验步骤

若继续张量路线，最具体的两个新问题是：

1. 以原始无迹键场的正谱为起点，控制切向动量趋零时的逆三阶谱矩一致可积性，或用另外的反射／表示恒等式排除 \(\mathsf F-\mathsf J\) 的角向二阶非局部项。单有每条轴线的二阶展开不足以做到这一点；即使获得联合 little-o，也应重新计算紧轮廓 OS 预算，而不是立即声称统一应力范数。
2. 对某个明确的正半侧标量 packet，直接保留原始键权重证明 mixed response 与候选范数的比例下界。源系数缩放会同时改变分子分母，不能由重新归一化代替该任务。若目标是本 unit 的 SCT 余项，还须先证明其真实剩余插入属于可控方向键扇区，或分别处理迹与四次极向量分量。

这两项是从已核查结论导出的研究方向，不是本备忘新证明的定理。当前可以复用的是 (A1)–(A5) 及其精确源约定。原始 O1–O5 没有因此被解决。

本次审查没有运行数值物理模拟、截断 current 枚举或自动定理证明。正文与 review 的 accepted 标签没有替代上述独立重算。热变形附录所引用的 `native-energy-independence.md` 指数矩／Gibbs 密度模块，以及辅助文件提到的整个 continuum stress certificate，均不是本次核心判断的输入，未被扩称为本次独立认证。
