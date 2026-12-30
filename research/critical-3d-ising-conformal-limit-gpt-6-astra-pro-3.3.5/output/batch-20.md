# 第二十批：原生记录的不确定性剖面与平面目标的全过程连接

2026-10-08 UTC，Ising 3.3.5。报告作者：root。

本批得到两项适用范围明确的解析推进。**UP** 为独立抽取的有限原生自旋记录证明加权熵和最优完整恢复概率的双侧界，并把上一批原临界模型的信息／磁化方向分离延伸到对数时间窗口。**PG** 保留 3.3.3 MNP 的全部原模型、观测和尺度假设，将其有限时间 native 比较推广到整个时间半轴，目标限于系数支撑在观测平面上的有限组探针的标量 Lipschitz 函数。

两项均没有给出固定正 Binder 幅度，也没有证明完整原题。原始目标、条件与未付预算继续按 [原题](../input/problem.md) 和 [open estimates](../work/open-estimates.md) 保留。

## 1. 本次接续与只读远端核对

接续时先核对到：第十九批已经在 `efe591db16eb819b7cc0e745f8dafb1765b4ef99` 发布。旧接续摘要中的“待发布”不是当前远端事实。因此先重做完整本 unit 树、既有发布回执、不可变 commit 及报告／source／audit 原文核对，没有重复提交第十九批。重新核准的本 unit 树为 `1afb2e96e5736b59c5f5492304184b7ad68178e0`，含 443 个 blob 和 6 个目录条目。

本批数学来源固定在 `f947a5041cab0eba0b5badb1c9fd8c1643704978`。写入前已确认隔离副本与该本 unit 基线一致；之后一次完整 refresh 到 `58f69d8277dea1d611613445dac54b24bf2ee52d`，本 unit 树仍完全相同。远端可见其他 unit 活动不等于旧会话后台已经终止，也不能恢复未发布内容。本批继续使用只修改自身目录、最新父树上构造变更、非强制 expected-parent 更新和完整远端回读的发布方式。

此前八个 unit 的初审保留在 [第十七批 peer survey](../input/batch17-peer-survey.md)，其后变化按第十八、十九和本批来源表增量核对。上述晚到 main 又增加 3.3.6–3.3.10 五个 unit 的初始化文件，以及 3.3.4 的有限端点响应批次；读取边界和文件身份收入 [本批 source](../input/batch20-source.json)。新增 unit 的研究计划不被记作已证明成果，各 unit 的地位与证据标准相同。所有其他 unit 文件保持只读。

## 2. UP：实际相关 Ising 记录的加权不确定性

证明与完整非作者复核分别见 [UP 主稿](../work/native-record-uncertainty-profile.md)、[UP 复核](../work/review-native-record-uncertainty-profile.md)。作者为 root、concurrency_audit；复核者为 peer_survey_a。

取原零场临界最近邻 Ising 自旋，确定速率 \(q_i\ge0\)、\(\sum_iq_i<\infty\)，以及实际观测
\[
Y_i(t)=\sqrt{q_i}\sigma_i t+B_i(t),\qquad
\mathcal G_T=\sigma(Y_i(s):0\le s\le T,\ i\in\mathbb Z^3).
\]
有限集合 \(A=A(U)\) 由元数据 \(U\) 决定；\(U\) 独立于整份新抽自旋和噪声。设 \(E|A|<\infty\)，并定义
\[
g(v)=\frac{e^{-v/2}}{\sqrt{1+v}},\qquad
\Gamma_u(T)=\sum_{i\in A(u)}g(Tq_i).
\]
这里 \(H_u(T)\) 是给定 \(U=u\) 后、再对观测输出平均的记录条件熵；\(P_{\rm succ}(T\mid u)\) 是同样平均意义下，利用整份观测最优恢复全部 \(\sigma_{A(u)}\) 的成功概率。UP3–4 证明存在仅依赖局部场界 \(6\beta_c\) 的固定正数 \(c,C\)，使
\[
\boxed{c\Gamma_u(T)\le H_u(T)\le C\Gamma_u(T)},\qquad
\boxed{e^{-C\Gamma_u(T)}\le P_{\rm succ}(T\mid u)
\le e^{-c\Gamma_u(T)}}.
\]
此外 \(1-P_{\rm succ}\le\min(1,C\Gamma_u)\)。这些是所有有限 \(T\ge0\) 的界，包括空记录和零速率；不要求记录中的 Ising 自旋彼此独立，不是对每一个观测输出的后验原子界，也不覆盖依赖新抽自旋或观测选择的记录。

下界的关键是保留真实 Gibbs 条件律。熵链式法则中进一步给定某点之外的全部自旋后，剩余单点的条件场绝对值不超过 \(6\beta_c\)，其路径观测化为一个有界先验偏置的二元 Gaussian 信道。完整恢复的上界则选择加权和至少占一半的棋盘子集，给解码器透露其补集；在这个明确加强的信息条件下，剩余单点先验与噪声才成为乘积。恢复下界由逐点符号解码器给出，其错误在给定整份自旋后独立，错误概率与自旋取值无关。

### 标量常数与已有文献归属

对 \(P(X=x)=e^{hx}/(2\cosh h)\)、\(|h|\le6\beta_c\) 及 \(\sqrt vX+N\)，稿内直接证明
\[
H(X\mid\sqrt vX+N)
=\sqrt{\frac\pi2}\operatorname{sech}h\,
v^{-1/2}e^{-v/2}\,[1+O(v^{-1})],
\]
以及 MAP 错误率的首项 \(\operatorname{sech}h\,e^{-v/2}/\sqrt{2\pi v}\)，误差对有界 \(h\) 一致；另给全部 \(v\ge0\) 的双侧比较。两种首项常数属于已有离散 Gaussian 信道高信噪比理论，准确归属 Alvarado、Brännström、Agrell、Koch 的 [arXiv:1212.6526v4](https://arxiv.org/abs/1212.6526v4)，后刊于 IEEE Transactions on Information Theory 60(2), 1061–1076 (2014)，DOI [10.1109/TIT.2013.2291865](https://doi.org/10.1109/TIT.2013.2291865)。本批不把这些常数认作新发现。

根作者与复核者直接读取了该文模型、自然对数约定、Theorems 1–3 与邻近说明；不声称重读整篇附录。UP 自足证明补足这里所需的有界偏置一致性和全时间比较，再将其组织进真实相关 Gibbs 记录、随机元数据和临界 native 应用。

## 3. 原临界 native 应用：更长的信息／源方向分离窗口

以下沿用 [NE](../work/native-late-entropy-source-separation.md) 自己已经固定的 SQ 列表和原 native 律。令
\[
w_i=e^{-|i|^2/(2R^2)},\quad X_R=\sum_iw_i\sigma_i,
\quad V_R=EX_R^2,\quad\lambda_R=E(X_R\sigma_0),
\quad q_i=w_i/\lambda_R.
\]
标记端点按 \(w_aw_bG(a-b)/V_R\) 抽取，\(S\) 是一个原 sourced current 的 marked odd-edge 分量；\(A_R=S\cap B_{b_0R}\) 使用 NE 的同一个固定 \(b_0\)。没有换成 sourced-plus-vacuum 的完整分量 \(C\)。NE 已给出元数据事件 \(\mathcal E_R\)，其概率至少为固定 \(\eta>0\)，且在事件上 \(|A_R|\ge cR\)；同时 \(\lambda_R\ge cR^{3/2}\)。UP 没有把这一旧的路径事实重新记作几何突破。

在 \(T_R=\lambda_Rs_R\) 时，UP 得到
\[
H(\sigma_{A_R}\mid\mathcal G_{T_R},U)
\asymp E\sum_{i\in A_R}g(s_Rw_i)
\ge cR g(s_R).
\]
用 \(F_R=X_R/\sqrt{V_R}\) 定义增加 hard 自旋记录后的 posterior 差 \(Z_R(t)\)，并记其 source covariance-difference 平方的加权平均为 \(\mathcal B_R(t)\)。NE 的两个不同 source 尾界仍为
\[
\int_{T_R}^{\infty}\mathcal B_R(t)\,dt
\le\frac{4K_0}{\lambda_Rs_R},\qquad
E\sup_{t\ge T_R}|Z_R(t)|^2
\le\frac{36K_0}{\lambda_Rs_R}.
\]
原微观均值差的 trace 尾则等于上述 hard-record 条件熵的两倍；其等式使用所有 bulk 速率严格为正所给出的最终恢复。这个 trace 与两个 source 量分别定义，不能混写。

取任意固定 \(0<\varepsilon<2\)，
\[
s_R=(2-\varepsilon)\log R
\quad\Longrightarrow\quad
H(\sigma_{A_R}\mid\mathcal G_{T_R},U)
\ge c\,\frac{R^{\varepsilon/2}}{\sqrt{\log R}}\longrightarrow\infty,
\]
而两个 source 尾都趋零。在 \(\mathcal E_R\) 上，最优完整恢复成功概率一致趋零；无条件恢复失败概率的结论仅为至少 \(\eta-o(1)\)，不是趋于一。

还能取
\[
s_R=2\log R-(1+\varepsilon)\log\log R,
\qquad \varepsilon>0,
\]
使熵下界按 \((\log R)^{\varepsilon/2}\) 发散。一般充分条件为 \(Rg(s_R)\to\infty\)，同时让 source 尾消失还需 \(\lambda_Rs_R\to\infty\)。这些晚尾结论不使用 \(\delta_R\to0\)。它们给的是一个下侧恢复障碍窗口；没有把非齐次权重 \(w_i\) 当成常数，也没有证明原 native 的尖锐恢复阈值。

## 4. PG：自然平面所支撑目标的整个时间半轴

证明和完整非作者复核入口为 [PG 主稿](../work/plane-supported-native-globalization.md)、[PG 复核](../work/review-plane-supported-native-globalization.md)。作者为 peer_survey_b、root；复核者为 concurrency_audit。输入是 3.3.3 已发布的 [MNP](https://github.com/TheorySwampland/ising-model/blob/f947a5041cab0eba0b5badb1c9fd8c1643704978/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/mixed-native-natural-plane-process.md)，其 finite-head 结论及原有证明归属完整保留。

本节的“同一 SQ”专指 MNP 自己固定的整数列表与半径约定；不把它与 NE、RC 的列表自由识别，不声称取交集仍保留任意缺陷趋零分支。令 \(\zeta_R\) 为平面 \(P=\{0\}\times\mathbb Z^2\) 上固定非零、非负光滑紧支撑剖面，或指定的完整 Gaussian 平面剖面。保留它的真实算子标定
\[
\lambda_{\zeta,R}=\|\sqrt{\zeta_R}G_P\sqrt{\zeta_R}\|,
\qquad q_i=\zeta_R(i)/\lambda_{\zeta,R},
\qquad P_R=\frac R{\sqrt{V_R}}\sum_i\zeta_R(i)\sigma_i.
\]
分母仍是原 bulk 方差，\(\lambda_{\zeta,R}\) 是算子范数。MNP 的既有输入给出 \(\lambda_{\zeta,R}\asymp\lambda_R/R\)、\(W_{\zeta,R}=\sum_i\zeta_R(i)\asymp R^2\)、\(V_R\asymp R^3\lambda_R\)，因此
\[
\kappa_{R,\zeta}
=\frac{R^2\lambda_{\zeta,R}W_{\zeta,R}}{V_R}
\le K_\zeta
\]
在既有尺度尾上一致成立。目标系数全在正速率坐标上，于是实际观测具有一个噪声方差为 \(\kappa_{R,\zeta}/T\) 的线性估计器；没有在平面外除以零速率。

PG 覆盖确定的有限组 signed 探针的标量 Lipschitz 函数 \(F_R=\varphi_R((V_R^{-1/2}\sum_i b_{j,i}\sigma_i)_{j=1}^m)\)，其坐标 Lipschitz 常数 \(\ell_j\) 满足固定包络 \(\sum_j\ell_j|b_{j,i}|\le LR\zeta_R(i)\)。在真实 Gaussian 后验下，\(LP_R\pm F_R\) 都递增，FKG 因而给 \(\operatorname{Var}(F_R\mid\mathcal G_T)\le L^2\operatorname{Var}(P_R\mid\mathcal G_T)\)。对原观测与加上完整 hard native 记录这两个各自的滤过分别使用估计误差、Itô 和 Doob 界，得到
\[
\int_T^\infty\mathcal B_F(t)\,dt\le4L^2K_\zeta/T,
\qquad E\sup_{t\ge T}|Z_F(t)|^2\le36L^2K_\zeta/T.
\]
hard native 集仍是原 bulk 源的 \(S\)，可含平面外点；只限制被预测的目标。平面观测最终恢复该目标，并没有恢复所有平面外 hard 自旋。

记 MNP 已证明的有限头误差为 \(k_R(T)\)，在其规定的同一 SQ、\(\delta_R\to0\) 分支上，对每个固定有限 \(T\) 有 \(k_R(T)\to0\)。PG15 严格给出
\[
\boxed{\begin{aligned}
E\sup_{t\ge0}|Z_F(t)|^2
&\le L^2\left[(15+24\rho T+3\rho^2T^2)k_R(T)
+36K_\zeta/T\right],\\
\int_0^\infty\mathcal B_F(t)\,dt
&\le L^2\left[(1+2\rho T)k_R(T)+4K_\zeta/T\right].
\end{aligned}}
\]
先固定 \(T\) 令 \(R\to\infty\)，再令 \(T\to\infty\)，两项均趋零。没有要求小滤过 posterior 在大滤过中也是鞅；没有从定性 finite-head 收敛冒出一个增长时间的定量缺陷率；也没有扩大为完整 posterior-law 定理或对不可数目标类的随机 supremum。

### 支撑条件还给出一致低谱控制

对 \(K_R=\sqrt qG\sqrt q\) 和 \(u_i=R\zeta_R(i)/\sqrt{q_i}\)，仅在正速率坐标定义 \(u\)。令 \(\nu_R^{\rm pl}\) 为向量 \(K_R^{1/2}u\) 的谱测度再除以 \(V_R\)。PG12 证明
\[
\int_{(0,1]}s^{-1}\nu_R^{\rm pl}(ds)\le K_\zeta,
\qquad \nu_R^{\rm pl}([0,\epsilon])\le K_\zeta\epsilon.
\]
其总质量是 \(\operatorname{Var}P_R\)，不被擅自归一为一。一致逆矩排除移动尺度弱极限在零点积累质量；仅有每个固定 \(R\) 无零原子本来不足。这个结论不适用于具有未观测系数的 bulk／辅助目标，不消去 MNP 那些目标可能有的零原子，也没有证明 PH 所需的原输出与自身匹配 Gaussian 输出之间的桥梁。

## 5. 来源、独审和没有采用的捷径

UP 的独审全文重建 UP1–21；PG 的独审全文核准 PG1–15，包括 plane 归一、正速率支撑、uniform 逆谱矩及两次极限。每份新主稿的复核者均未参与该稿推导；报告另有 [完整非作者范围复核](../work/review-batch-20.md)。读过旧稿或作过旧稿作者，不被计作本批新增的独立审查。冻结对象、复核意见、实际来源深度和所有变更身份由 [source](../input/batch20-source.json) 与 [binding audit](../input/batch20-source-binding-audit.json) 记录。

本批完整读取了新到的 3.3.3 NPC、3.3.2 MP、TQ、VW 主稿及 NPC 完整复核。它们推进的是各自准确规定的自然平面三次响应、质量加权删除和 complete-component W3 端点；没有把 complete 分量 \(C\) 的结论转成 native \(S\) 的结论，没有把原输出到删除输出的距离转成原输出到自身匹配 Gaussian 的距离。这些新端点帮助确定比较对象，但不是 PG15 的额外前提。

对原 native 正容量的另一条只读探索仍未得到新的正幅度输入。已有点删除响应和 log-supermodularity 不能自动给出所需宏观单点占据预算；高温随机线的几何文献也没有被用于临界路径维数。没有把有限搜索未找到一个定理写成“不可能”或全领域不存在的证明。相关试探没有单列未经复核的新主稿。

本批为解析证明和资料／完整性核验，**新增数学程序运行、旧 checker 重跑与模拟均为零**。字节计数、哈希、JSON 和 Git 树比较属于来源及发布完整性核验。预期只新增八个本 unit 文件、更新五个本 unit 导航／状态文件；不改旧主稿、旧复核、check 目录、root 或其他 unit。实际发布完成与否以之后的不可变 commit 和远端回读为准，本报告不预先声明待执行写入已经成功。

## 6. 与完整原题的距离

| 原题或必要接口 | 本批之后的准确状态 |
| --- | --- |
| 原 native 的非退化 source 见证／固定正 Binder 幅度 | 仍缺。UP 的微观信息可以发散而 source 尾消失；PG 是缺陷趋零分支上的上界，不能自行形成矛盾。 |
| complete 到 native 的正容量传递 | 仍缺。上一批 IB 改善的容量和 Binder 下界仍可能随尺度消失；本批未把 \(C\) 换成 \(S\)。 |
| 任意坏尺度上的选择与控制 | 未付。NE 和 MNP 各自已固定的 SQ 条件被原样保留。 |
| 固定 \(\Delta\in(1/2,1)\)、固定纯幂归一和全部实 mesh 的唯一非零场极限 | 未证；有限时间／同 SQ 过程比较不提供这些量词。 |
| 全部矩、OS 条件、光滑离对角核和完整特殊共形协变的联合闭合 | 原有条件接口保留；完整应力／Ward 与接触、无穷远预算仍没有全部支付。 |

后续仍应争取原 native 几何与宏观源方向之间的正下界，或付清一个不同的、保留真实测度的正见证。UP 将“原记录尚难恢复”与“宏观 source 有正增益”定量分开，PG 则明确了零速率平面观测中哪些目标确实可完成全过程比较。这两项使现有条件推理更精确；完整的三维临界非高斯共形标度极限仍没有在本研究中证明。
