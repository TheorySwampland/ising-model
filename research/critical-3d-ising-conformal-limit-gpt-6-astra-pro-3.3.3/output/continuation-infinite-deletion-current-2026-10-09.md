# CK 接续：临界电流核与实际 IIC 外部条件分解

Unit **Ising 3.3.3**。本批接续既有 UC/FE/ID/AR，原“三维临界 Ising 模型的非高斯共形标度极限”仍 **OPEN**。本批采用冻结的 [CK 主稿](../work/critical-current-kernels-and-iic-exterior-disintegration.md)与[完整非作者全审](../work/review-critical-current-kernels-and-iic-exterior-disintegration.md)，不改数学原串。

## 1. 本批支付的接口

UC 已提供所有临界删点、删边图的连续自旋核。CK 从真实有限图整数电流展开出发，把该核变成自由电流核，并进一步识别**原 IIC 实验里已经抽到的外部两色电流**。只构造一个可重新抽样的核并不足以完成后一结论；CK14–17 另行证明完整组件 mask 与局部整数 counts 的联合收敛，因而识别实际条件律。

设 \(H\subseteq\mathbb Z^3\) 保留的最近邻边都取原 \(\beta_c\)，其余耦合为零、外场为零。固定有限偶源 \(A\) 的实际分母为
\[
d_H(A)=\mu_H(\sigma_A).
\]
真空 \(A=\varnothing\) 时 \(d_H=1\)，核 \(Q_H^\varnothing\) 定义于全部有效 mask。非空源仅在开域 \(d_H(A)>0\) 上定义，未穿越零分母。删除的电流坐标取零，未构造自由奇源电流来代替 IIC。

## 2. 从精确整数概率到连续核

CK4 的有限边 counts 概率公式来自旧 FE15；其有限图非负性、指数级数归一化、一致性及有限星的真实奇偶约束逐项保留。Kolmogorov 延拓给出各图的自由电流律，有限自由盒收敛到该律；此处的唯一性是**自由盒极限唯一性**，不是全部可能的电流 Gibbs 态唯一性。

对固定有限边集 \(F\)，令 \(B_F\) 为端点集，
\(K_F=e^{2\beta_c|F|}\)，\(\epsilon_L(B)=\sum_{v\in B}m_{\Lambda_L}^+(v)\)。在所有删图上，
\[
\operatorname{TV}_F(Q_H^\varnothing,Q_{H\cap\Lambda_L}^\varnothing)
\le K_F\epsilon_L(B_F).
\]
对正分母偶源，真实自由盒分母最终为正，且
\[
\operatorname{TV}_F(Q_H^A,Q_{H\cap\Lambda_L}^A)
\le\frac{K_F\epsilon_L(A\cup B_F)+\epsilon_L(A)}{d_H(A)}.
\]
这里采用 sup-event TV，整数概率的 \(\ell^1\) 差除以二；没有遗漏该因子。旧 FE16 的一边均值给真空统一 count 尾，从而没有有限坐标质量逃到无穷值。固定局部真空核在整张 mask 空间中 TV 连续；源核只在正分母域局部连续。全乘积空间上得到 Borel 核，不宣称全记录 TV 收敛。

## 3. 原实验中的实际外部电流

保留原全 Gaussian 标记先验
\[
\pi_s(a,b)=w_s(a)w_s(b)G(a-b)/V_s,
\]
条件两色源为 \((ab,\varnothing)\)。重复物理点 \(a=b\) 保留根，奇偶源为空；未删去碰撞项。对固定有限完整根组件，有限电流权重分解和真实局部 count passage 给两条外部自由真空律的乘积。平移根并按原先验混合后，该核只依赖完整组件 mask \(C_s\)，因而仍是原实验的外部条件律。

AR 的独立返回控制允许先固定返回盒，再令源宽 \(s\to\infty\)，最后扩大返回盒，证明
\[
(C_s,n_{1,s},n_{2,s})\Longrightarrow
(C_\infty,n_{1,\infty},n_{2,\infty})
\]
的联合局部结论。完整 membership 与有限 counts 保持联合依赖；未用两个边缘收敛替代联合收敛。每条边的外部擦除只依赖其 count 与两端点 mask，故相同 passage 适用于实际擦除后的 currents。

结合连续核的另一侧极限，得到 CK17：
\[
\mathcal L_{\mathsf I}
 (n_{1,\infty}^{\rm out},n_{2,\infty}^{\rm out}\mid C_\infty)
 =
 \bigl(Q_{\mathbb Z^3\setminus C_\infty}^{\varnothing}\bigr)^{\otimes2}
 \quad\text{对几乎每个 IIC mask}.
\]
条件核本身定义于全部 mask；与原实际实验的条件版本相等只需几乎处处。单调类把生成柱事件的相等扩展到完整乘积 sigma 域，这不等于全记录 TV 收敛。结论没有通过“令无限多条边关闭”的零概率条件化构造。

## 4. 假设、限序与剩余缺口

上述模型始终为原三维最近邻、零场、裸耦合固定的临界模型。观察边数固定时 \(K_F\) 有限，但其随边数指数增长；\(\epsilon_L\to0\) 仍无宏观定量速率。CK 不支付 moving-window 比较、MI 的宏观会议成本、正 Binder/native 幅度、固定纯幂归一化或全实网格共形场。

该条件律只涉及实际**电流**外部，并未识别既有自旋副本在 current record 下的条件律。CK17 的条件 sigma 域为完整组件顶点集；未再扩大到内部完整 counts 或任意适应性外部观测。任意无限删图上真空两流组件是否有限也不由 CK 单独宣称。后续研究须另证这些接口。

原 SQ、原源法则和既有 \(\delta\) collapse 家族不变。RM/LG 使用 \(3-c=-\kappa_4/V^2=2\delta\)，PCC/XC/NQ 等使用 \(\delta=(3-c)/2\)；本批未产生新的 collapse 子列或正下界。

## 5. 作者、全审与完整来源

Root/Lacia 为 CK 唯一新作者，作者主稿 215 LF，不投自身非作者票。new_unit_intake 在接触任何 CK 公式或 request 前，已冻结 17 件独立旧来源准备。全审重建全部 215 LF、CK1–17、未编号陈述、所有限序及十项 request；97 LF 完整审稿为 **PASS、必改 0**。Root 已全文接收该 97 LF 审稿，未改原件。旧 UC/AR/GM 等角色已披露，只计本次一份新 CK 全审。

本批保存两原包 58 件、两份规范原串和上一 UC 实际回执。作者既有 FE/ID 主稿新全文复读 475 LF，AR130–197 新选读 68 LF 与既有完整阅读重叠；其余保留来源分项入账，不冒充全部新审。作者保留 ADC-v4 renderer286–346 的 61 行实际旧范围，没有新检索或整篇阅读。

审者九旧源范围为 fresh 全文 760 LF、fresh 选读 87 LF、去重 retained 700 LF，共 1547 LF；候选前 ADC-v4 primary 选读 87 renderer 行单列，不混入数学主稿行数。外部全文和解析缓存都在原包之外，只保存 URL、版本、选读范围与实际响应身份。各作者、审者阅读范围不互相继承。

数学程序、数值或符号试验、received-helper 执行均为 0。作者两次自写 uv 元数据操作、审查阶段两次自写 uv 元数据操作、审者旧准备的一次操作各自保留。完整[来源审计](../input/infinite-deletion-current-source-audit.md)、[清单](../input/infinite-deletion-current-source-manifest.json)及[原件索引](../input/infinite-deletion-current/README.md)可追溯全部对象。

## 6. 并发与发布边界

准备阶段固定远端为 f3c718c0ae26d8282fe3049ae5a03b7ff0a7ce92，真实 commit.tree 为 e8b4b8d88b81b727c635f408c44276a97141d626，共 11341 个叶对象。实际重新读取 commit 与三份固定-ref 导航正文；树与上一已完整核验 UC 真树相同，故复用其不可变完整子树闭包，未声称新做全库 recursive GET。相对上一 UC 树，准备差异为零。

旧同 unit 后台先前仍有发布，完全退出及未发布状态仍未知。本批只在本 unit 增加新路径并向三份当前导航作可逆纯插入；所有其他叶对象的 mode/type/blob 必须保留。Root 在准备中一次误猜旧 stage-config 文件名，读取返回不存在；未据此写任何数学原件，随后用文件清单定位并完整读取自写 helper。该本地读取事件不构成数学程序或远端失败。

上一 [UC 实际回执](../input/infinite-deletion-current/random-infinite-deletion-publication-receipt.json)已在任何 CK 导航改动之前归档。其 commit 为 f3c718c0ae26d8282fe3049ae5a03b7ff0a7ce92，74 件固定提交完整正文全匹配。当前 CK 文稿只记录准备与采用，**不预写 CK 的 CAS 成功或实际回读结果**。后续以最新实际父树、明确 expected-SHA 的非 force 更新，以及全部固定提交全文回读为准。

## 7. 原始目标

原目标仍要求一个固定 \(\Delta_\sigma\in(1/2,1)\) 与固定正纯幂归一化，在全部实网格尺度上得到唯一非零实温和广义场、全部 Schwartz 矩、规定两点函数、Euclidean/OS/RP/聚类、分离点光滑、非高斯及完整 Möbius 共形协变。UC/CK 给出格点随机删域的严格核接口，并未证明这组原始结论。后续继续处理实际源、原占据和宏观非高斯幅度，原问题保持 OPEN。

