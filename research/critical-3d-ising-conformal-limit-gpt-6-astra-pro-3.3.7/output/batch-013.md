# 第十三批：孔几何、三 pin 四源与条件 Gaussian 刚性

Unit：**Ising 3.3.7**。日期：**2026-10-12 UTC**。负责人：root / Lacia。

**完整原题仍 OPEN。** 本批将三处研究接口推进到具体命题：用真实孔间影响控制许多孔口的一次集体擦除；用三个分离 pin 的非线性预测能量定位 connected 四点的自然尺度；利用 Hardy 不确定性原理，识别潜在 Gaussian bulk 分支下的完整有限磁源条件试验。前两项仍缺原四点非退化下界，第三项是 Gaussian 分支的必要结构，均未构造目标共形场。

本批固定入口为 main **63a39a234d604e289221b6c7de66893e6e23f8b2**，自己的 294 个已发布叶全部与本地一致。实际发布父提交、并发保留与完整文本回读由后置发布收据另行记录。

## 1. 完整目标与前提

模型保持原三维、单位最近邻耦合、零场临界自由无限态。目标为同一固定 c>0 和 Δ∈(1/2,1)，

\[
\Phi_a(f)=c a^{3-\Delta}\sum_{x\in\mathbb Z^3}\sigma_x f(ax),
\]

沿全部实网格 a↓0、无子列的强 S′ 法则和所有实 Schwartz 混合矩收敛，极限非 Gaussian，满足完整标量 OS/聚类、分离点光滑核、精确 Riesz 二点规范及包括 SCT 的全部有限像 Möbius 协变。入口和两份题面输入完整读取后，未缩减要求。

下文 **H2** 是尚未证明的全实网格归一化 Riesz bulk 二点极限。**G** 另指原 bulk 的每个固定有限 Schwartz 测试向量有 Gaussian 法则极限。本批凡使用它们均明确标出；没有将条件命题当作原模型的无条件标度定理。

## 2. Hardy 刚性识别原平面的有限磁源试验

完整主稿：[positive-kernel](../work/positive-kernel.md)。完整独审：[review-positive-kernel](../work/review-positive-kernel.md)。

### 从两个物理半空间到随机条件 law

固定与网格 a 无关的有限个实测试函数 \(f_1,\ldots,f_r\in C_c^\infty((0,\infty)\times\mathbb R^2)\)，令 U_a=(Φ_a(f_i))、B 为完整原平面自旋 sigma-field，并定义

\[
\mathsf M_a=\mathcal L(U_a\mid B),\quad
V_{ij}=Q(f_i,f_j),\quad C_{ij}=Q(f_i,\theta f_j).
\]

原无限态的条件半空间乘积给一个概率测度恒等式：

\[
E_\pi[\mathsf M_a\otimes\mathsf M_a]
=\mathcal L_\mu(U_a,\theta U_a).
\]

在 H2＋G 下，右侧有 Gaussian pair 极限。本批发现并全文核对的外部输入是 Zheng–Zhou 的一般交换列刚性定理。其核心机制来自 Hardy 不确定性原理：对条件差分 law 作任意事件截取，实空间和 Fourier 空间同时受到临界匹配 Gaussian 支配，条件差分 law 因而固定；Cramér 分解再识别条件 Gaussian law。这一一般定理和机制归属原作者。

本 unit 新支付的部分是实际离散随机核的分布紧性、所有聚点唯一识别，以及指数目标的极限传递，得到

\[
\boxed{\quad
\mathsf M_a\Rightarrow N(G,V-C),\qquad G\sim N(0,C).
\quad}
\]

这是 \(\mathcal P(\mathbb R^r)\) 中随机概率测度的分布收敛，沿全部实网格成立。结论逐个固定有限源族、固定紧参数域使用，未给整个微观平面 sigma-field 的极限，也不包含无限或随网格变化的源族。多页条件副本的极限由这个结果推出，没有假定一个人工多页图满足 G。

### likelihood、充分统计量与隐藏 Gaussian 响应

实际磁源只扰动原 bulk，平面 likelihood 为

\[
\Lambda_{a,u}
=\frac{E(e^{u\cdot U_a}\mid B)}{E e^{u\cdot U_a}}.
\]

对固定有限源维数、任意固定参数立方体 K 和有限 k，

\[
(\Lambda_{a,u})_{u\in K}
\Rightarrow
\big(e^{u\cdot G-\frac12u^\mathsf TC u}\big)_{u\in K}
\quad\text{于 }C^k(K).
\]

全强度指数包络另行支付截断尾和所有固定阶 likelihood 混合矩。更强地，在同一个原 π 空间，对每个有限 p≥1，

\[
E_\pi\sup_{u\in K}
\left|\Lambda_{a,u}
-e^{u\cdot m_a-\frac12u^\mathsf TC u}\right|^p\to0,
\qquad m_a=E(U_a\mid B).
\]

于是实际非线性条件均值向量 m_a 对这族有限磁源渐近充分。主稿用共同基准耦合及其条件分布明确构造两个方向的 Markov 核，证明紧参数试验与 \(\{N(Cu,C):u\in K\}\) 的双向 TV 缺陷趋零；没有要求离散 score 法本身以 TV 趋于连续 Gaussian。

对每个固定有限 smooth trace 向量 Y_a，还识别了 (m_a,Y_a) 的联合 Gaussian 极限。借助已审 LS 的最优线性解码器，旧的非线性余量

\[
N_a=E(U_a\mid B)-P_{\mathcal L}U_a
\]

满足 \((N_a,Y_a)\Rightarrow(N,Y)\)，其中 \(N\sim N(0,R)\)、\(R=C-L\)，并且极限 N 与所选固定有限 trace 的极限向量 Y 独立；固定测试函数 f₁,…,f_r 线性独立时 R 正定。最优投影的近似只保证 L²，因此此处只声称残差的法则与二矩，未虚增其所有高矩。

这补上上一批仅识别二阶 Gram 的边界，也表明正的微观非线性余量可以由一个额外 Gaussian 响应承载。对固定有限 smooth trace 加固定正强度 Gaussian 噪声组成的观察，旧 RO 对任意 Markov 核恢复该实际有限源试验的 TV 障碍仍成立；新的充分统计量使用全部微观平面，二者相容。条件 covariance 还必须趋于确定的 V−C，每个固定阶 j≥3 的条件 cumulant 必须消失；与这些必要条件冲突的原模型下界仍待发现。

## 3. 原孔间影响给出更多同时擦除的稳定性

完整主稿：[hole-geometry](../work/hole-geometry.md)。完整独审：[review-hole-geometry](../work/review-hole-geometry.md)。

令 A 是确定孔集，Q_A=E[·|σ(P∖A)]，e_A(Y)=∥(I−Q_A)Y∥²。对实际上半空间预测 M_a，已审 AP 将 e_A(M_a) 识别为原上下 bulk 源的平均条件 connected 响应。

令 S_H(r) 是原自由半空间的边界两点函数，b(r)=tanh²(β_c)S_H(r)。只保留两个平面孔的零场比较图可精确消元：

\[
\Xi(r)=\tanh\!\left(\beta_c\mathbf1_{\{|r|_1=1\}}
+2\operatorname{arctanh}b(r)\right)\le G((0,r)).
\]

DSS 移去共同 signed 钉场后，给实际平面单点条件影响 c_ij≤Ξ(j−i)。该比较没有将原平面边缘假定为两体 Ising 法。

若

\[
\rho(A)=\sup_{i\in A}\sum_{j\in A\setminus\{i\}}\Xi(j-i)<1,
\]

则无需 H2 即有

\[
\boxed{\quad e_A(Y)\le\frac1{1-\rho(A)}
\sum_{i\in A}e_{\{i\}}(Y).\quad}
\]

有限孔的证明直接控制真实条件热浴的振幅与特征值；无限孔另用条件 Gibbs 唯一性推出孔尾平凡，再作反向鞅极限。因此没有遗漏条件尾信息，也不付随孔数增长的指数常数。这个谱隙仅属于满足行和条件的孔内条件法。

采用 H2 下已审 SI 的原态平均单孔增益，得到

\[
e_A(M_a)\le\frac{C_f a^{2\Delta+1}}{1-\rho(A)}
\sum_{z\in A}(1+|az|)^{-4\Delta}.
\]

| 同时擦除的几何 | 新的容量与非线性损失界 |
| --- | --- |
| 固定宏观方块内，格点间距 \(\ell_a=\lceil L a^{-(1-\Delta)}\rceil\)，固定 L 足够大 | 孔数 \(\asymp a^{-2\Delta}\)，容量 O(a)，且 \(\|(I-Q_A)N_a\|_2\le\varepsilon_a+C(a^{1/2}+a^{2-2\Delta})\to0\) |
| 一整条适当固定稀疏的无限孔线 | 容量 \(O(a^{2\Delta})\)，损失 \(\varepsilon_a+C(a^\Delta+a^{3/2-\Delta})\to0\)；源尾支付所有远孔 |
| 最小孔间距至少固定 ℓ，计数界 \(\#(A\cap B(u,r))\le C_0(1+r/\ell)^s\) 对所有 u,r 成立，0<s<2Δ，并满足 \(\rho(A)\le\rho_0<1\) | 容量 \(O(a^{2\Delta+1-s})\)，HG37 给两个严格正幂的非线性损失 |

ε_a 是既有最优线性解码器的无速率误差，没有乘孔数或谱隙损失。这些几何中剩余平面保留全部原正余量 R_Δ(f)。它们扩展了旧的任意形状 k_a=o(a^(−Δ)) 孔数门槛；尚不覆盖连片宏观孔。

正孔磁化势本身也有精确饱和式 \(V(\{z,w\})=[V(\{z\})+V(\{w\})]/[1+b(w-z)]\)。GHS 使 V 次模，但一个原诱导六点自由 NN 梯子给

\[
e_{\{1,2\}}(M)-e_{\{1\}}(M)-e_{\{2\}}(M)
=2b_\beta^2r_\beta(1+r_\beta)>0.
\]

所以容量次模不能从磁化势次模转移；行和比较中的常数确有必要。这是通用中间机制的解析反例，不是原无限临界目标的反例。

## 4. 三个分离 pin 与原 connected 四点

完整主稿：[aperture-four-source](../work/aperture-four-source.md)。完整独审：[review-aperture-four-source](../work/review-aperture-four-source.md)。

### 实际八模式法下的精确三点公式

这里 K={z₁,z₂,z₃} 是**保留**的三个 pin，孔集是 P∖K；与上一节擦去一个稀疏孔集的操作不同。令 X=(τ_z₁,τ_z₂,τ_z₃)、C_K=E XXᵀ、g=E XU、b=C_K⁻¹g，定义

\[
R_K=U-b^{\mathsf T}X,\qquad
N_K=E(U\mid X)-b^{\mathsf T}X.
\]

所有期望均使用原零场平面的实际边缘法。有限能量使八种 pin 模式全有正概率，C_K 正定。奇函数空间由三个一次字符和一个三次字符组成，所以对 q=(E X₂X₃,E X₁X₃,E X₁X₂)，

\[
\boxed{\quad
\|N_K\|_2^2=
\frac{\kappa_\mu(R_K,X_1,X_2,X_3)^2}
 {1-q^{\mathsf T}C_K^{-1}q}.
\quad}
\]

分母严格正；正交化在实际模式权重下进行。与 raw bulk 四源的差有精确式

\[
\kappa(R_K,X_1,X_2,X_3)
=\kappa(U,X_1,X_2,X_3)
+2\sum_{\ell=1}^3b_\ell\rho_{\ell j}\rho_{\ell m},
\qquad \{j,m\}=\{1,2,3\}\setminus\{\ell\}.
\]

屏蔽使 E R_KX_i=0，故 κ(R_K,X_i,X_i,X_j)=0；全部重复 pin 接触项精确消失。不同但距离趋零的 pin 仍须另行控制。对 H2 下固定离面源 U_a(f) 和三个宏观分离 pin，原四源为 O(a^(3Δ))、屏蔽差为 O(a^(5Δ))，从而

\[
\left|a^{-6\Delta}\|N_K[U_a(f)]\|_2^2
-\big[a^{-3\Delta}\kappa(U_a(f),\tau_{z_1},\tau_{z_2},\tau_{z_3})\big]^2\right|
\le Ca^{2\Delta}.
\]

这是所有充分小实网格、固定分离紧集内的一致估计，不是单个三元组的形式幂次。

### 非线性预测能量与有号原四源的两向比较

固定非零非负 bulk 测试 f，及三个两两分离的非零非负平面测试 h_r。令

\[
T_{a,r}=ca^{2-\Delta}\sum_z h_r(az)\tau_z,\quad
\mathcal K_a=-\kappa(U_a(f),T_{a,1},T_{a,2},T_{a,3})\ge0,
\]

\[
\mathfrak E_a=a^{6-6\Delta}\sum_{z_1,z_2,z_3}
\prod_{r=1}^3h_r(az_r)\,
\|N_{\{z_1,z_2,z_3\}}[U_a(f)]\|_2^2,
\qquad
W_a=a^6\sum_{z_1,z_2,z_3}\prod_r h_r(az_r).
\]

AF17 证明

\[
\boxed{\quad
\frac{\mathcal K_a^2}{c^6W_a}-Ca^{2\Delta}
\le\mathfrak E_a
\le\frac{B}{c^3}\mathcal K_a+Ca^{2\Delta},
\qquad W_a\longrightarrow\prod_r\int h_r>0.
\quad}
\]

因此正 liminf 等价，趋零也等价。关键是原零场四源的固定符号及分离支撑上的一致上界；只有平方而没有这两个输入，不能推出有号幅度。随机流在这里仅按有限自由盒的完整着色/switching 证明使用，随后让固定有限源的自旋矩取体积极限；没有把加权连接幅度偷换成未控制逃逸的无限流连接事件。

**综合接口。** 旧 [boundary-screening 第 7 节定理 BS4](../work/boundary-screening.md) 及其[完整独审](../work/review-boundary-screening.md)，在 H2 加“对每个固定有限实 Schwartz bulk 测试族的联合法则极限”前提下，已支付 bulk/trace 联合法则与所有固定混合矩。因此在额外 G 分支，\((U_a(f),T_{a,1},T_{a,2},T_{a,3})\) 联合趋于 Gaussian，四矩一致可积，直接有 𝒦_a→0；AF17 再给 𝔈_a→0。等价地，将来若证明原 𝔈_a 的正 liminf，就能在 H2 下排除这个 Gaussian bulk 分支。此项是 root 提出的既有定理 BS4 与新 AF17 的组合，由 AF 独审者另行核对；未重新给旧 BS 发审票，也未证明正下界或完整场律存在。

### Gaussian 观测只用于组织同一原态的四源响应

补充取 Y_t=√t X+Z，其中 Z 为独立标准 Gaussian。单自旋长度固定，使实际 posterior 仍是原最近邻模型上的局部 signed 磁场 tilt。若 m_U=E(U|Y_t)、m_X=E(X|Y_t)，则修正量

\[
\mathfrak S_t(U)=m_U+t g^{\mathsf T}m_X-\sqrt t\,g^{\mathsf T}Y_t
\]

在每个 t>0 都满足

\[
E\!\left[\mathfrak S_t(U)\prod_{r=1}^3(d_r^{\mathsf T}Y_t)\right]
=t^{3/2}\kappa_\mu(U,d_1^{\mathsf T}X,d_2^{\mathsf T}X,d_3^{\mathsf T}X).
\]

这提取原有号四源，没有 Taylor 余项。弱观测另有完整维数界：|U|≤M、k 个 pin、tk≤1 时，noisy 最优线性超额和 E𝔖_t² 的首项都是 t³∑κ(U,X_i,X_j,X_k)²/6，总绝对余项至多 C M²t⁴k⁴。增长 pin 集中 M_a≤C_f a^(−Δ)，这项依赖不能省略。

同一 Brownian 观测 filtration 还给

\[
\|N_K\|_2^2=
\int_0^\infty E\left|\operatorname{Cov}(R_K,X\mid\mathcal F_s)\right|^2ds.
\]

积分可以由其他观测强度承载，故全程正能量不保证零强度三次系数有下界。原单 pin 校准更直接：\(N_{\{z\}}=0\)，但有限 t 的 noisy 超额严格正，首项完全由重复标签接触项产生。后验副本的真实分母和强观测端点的一次原模式权重均保留；没有更换原样本法。

## 5. 复核、来源与实际执行

三份主稿均由未参与各自形成的成员完成全文独审；审查绑定最终原始字节，而不只检查摘要。

| 主稿 | 独立审者 | 最终处置与修订 |
| --- | --- | --- |
| HG：孔几何，HG1–HG40 | positive_kernel013 | PASS v1；数学、来源适用范围、量词必修 0 |
| AF：三 pin 四源，AF1–AF40 | hole_geometry013 | PASS v2；1 项定义域必修：AF34 的除法式明确要求三个探针非零，防止零探针的 0/0。原稿其他数学字节不变，v1 身份与精确补丁保留 |
| PK：条件正核，PK1–PK50、PK-A 至 PK-F | root / Lacia | PASS v1；数学及执行描述必修 0 |

root 形成的“旧第 7 节定理 BS4＋AF17”组合另由 AF 独审者核对；综合审计也完整读取了旧 BS 正文与正式审查来检验该新用途。这不是重新给旧 BS 签一次 PASS。综合稿根据审计的只读准备建议写全了实 Schwartz 测试族的量词，并区分定理 BS4 与旧正文的同名公式。

主要外部输入的归属和阅读边界逐项保存。Zheng–Zhou 的官方全文及全部证明由 PK 作者、root 分别完整核读；Hardy 原五页返回 OCR 由 root 全读，但受损公式用精确陈述交叉核对，未将网页占位截图写成实际图像阅读；Cramér 原证明未全部取得，实际所需的 iid 差分特例在独审中另给完整证明。HG 作者与审者均实际核看 Lebowitz 的五张原页；审者另核对完整 DSS 主证明与 ADS 的三维适用范围。Lebowitz 两处归一化排印不一致已有记录，不是 HG 稿的修订项。

AF 的 finite-current 原始来源与 Gaussian 观测来源均按实际段落范围读取，作者另实际核看两张原 PDF 页；Gaussian 估计旧稿被后文纠正的低信号系数没有采用。有限 current 的无限体积使用只到固定源自旋矩和加权连接幅度；没有额外认定非局部流事件极限。更详细的每位读者范围、失败打开、截断补读与原文件身份在作者/审者交接及 source 中保留。

**本批新数学程序 0、旧 checker 重跑 0、模拟 0、数值枚举 0。** 新恒等式、谱隙、幂次、有限反例及试验等价全部解析推导和独立复核。来源下载、PDF 渲染、原页查看、文本/定界符/哈希检查及发布回读属于来源或元数据工作；没有用它们替代数学证明。

两份兼容的根 guide 均完整读过。本地根 AGENTS.md 有预先未提交差异，保留原样且排除发布；两份旧 pyc 也保持原字节并排除。本 unit 的旧 README 历史正文保持不变，只更新导航并在前面加入本批。其他 unit 地位平等、本批未新增采用其证明，也未写入其他 unit。

只把本 unit 的明确选定路径叠加到实际最新 main，并检查所有外部兄弟树、自己未选叶和候选全部选中文本。研究提交之后再生成无自指循环的发布收据。研究和来源可由 [source-013](../input/source-013.json)、[manifest-013](manifest-013.json)、[综合审计](../msg/batch013-review.md) 接续。

## 6. 下一项真正未付的估计

优先任务是一个明确的原模型下界：对固定非负离面 f 和三块分离非负平面权重 h_r，证明

\[
\liminf_{a\downarrow0}\mathfrak E_a>0.
\]

AF17 已说明这个估计与分离原四源的正幅度等价。已有的完整平面非线性能量正性只给所有微观信息合用时的预测增益；不同三 pin 条件预测没有已证的正交分解或定量下界。下一批可检验一种原 pin 法下的定量可观测性不等式，判断这份总能量是否必有自然尺度的部分落在三个分离位置上。若只能证明抽象函数空间中存在这样的分解，而不能保留原 Ising 权重、分离和尺度，便不算支付这一任务。

PK 同时提供另一个更明确的反 Gaussian 检验：在同一个实际完整平面条件核中，寻找不消失的条件 covariance 波动或固定高阶 conditional cumulant。H2＋G 已迫使前者趋零、后者消失，因此无需再猜测一个与原态无关的正核模型。但这些下界目前都未证明；PK 还说明 Gaussian 隐藏响应本身足以容纳旧的非线性能量，所以不能再仅靠“非线性预测有正能量”否定 G。

孔几何稿对稀疏擦除的定量稳定性可为这两种检验提供扰动控制。连片宏观孔仍超出现有行和方法；二孔磁化势的饱和只改善常数，没有产生新的长程幂次。保持三条路径的实际关系和各自缺口，可避免重新投入已被解析反例或刚性定理排除的捷径。
