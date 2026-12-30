# 第二十一批：原单正分量的容量与更强的四阶缺陷下界

2026-10-08 UTC，Ising 3.3.5。报告作者：root。

本批得到一个直接适用于原三维临界模型的新定量下界。令 \(T\) 为一份原 sourced current 的完整正支撑分量，\(\mathcal B_R\) 为下文的完整 Gaussian 加权二点平方和，则在全部充分大的实尺度上，
\[
\frac{c\lambda_R^2}{R^3\mathcal B_R^3}
\le E\operatorname{Cap}_R^F(T)
\le \frac{E\mathscr P_w(T)}{V_R}
\le 2\delta_R-\delta_R^2.
\]
接合第十九批已经证明的原 native 路径下界，在 RC/IB **同一个既有 SQ 列表**上得到
\[
\boxed{\delta_R\ge
\frac{c}{R^{2/5}[\log(2+R)]^{7/5}}.}
\]
这个统一下界比旧的 \(cR^{-1/2}\) 渐近更强。它仍趋于零，没有证明正的极限 Binder 幅度，也没有解决完整原题。完整证明见 [SPC 主稿](../work/single-positive-component-capacity.md)，独审入口为 [SPC review](../work/review-single-positive-component-capacity.md)。提交前的直接重合检查另发现 3.3.3 已由原奇分量路线发表同一 SQ 幂率；其准确范围与本批全部大实尺度公式的区别记于第 5 节。

## 1. 原始目标、接续依据与并发边界

[原题](../input/problem.md) 仍是最近邻、零场、自由临界态的原三维 Ising 磁化场：需要一个固定 \(\Delta_\sigma\in(1/2,1)\)、固定正归一化常数，以及所有实 mesh 趋零时唯一、非零、非 Gaussian 的完整随机广义场极限；包括全部实 Schwartz 混合矩、标量 OS 条件与 clustering、光滑离对角相关核、单位 Riesz 二点函数，以及全部适用有限 Möbius 变换的协变性。

已有条件性矩桥、Euclidean 对称、OS／接触整理等成果仍按原先假设保留。本批没有把这些已付接口退回“完全未证明”，也没有把它们改写成已经存在固定纯幂全族极限。最主要的未付输入依然是固定纯幂全实 mesh 的唯一非零 law、严格非 Gaussian 幅度与完整特殊共形闭合。

本轮从第二十批的实际发表提交 [39922bcb](https://github.com/TheorySwampland/ising-model/commit/39922bcbfd120b09e08e5186ae00f5240c56941e) 接续。数学来源固定于远端 main 的 [13e63525](https://github.com/TheorySwampland/ising-model/commit/13e635257ff78ef7da59c7dcd62d9c89bafb4f5b)，不是旧摘要里的待发布内容。该快照包含十三个研究 unit，本 unit 的完整树仍为 fd16104a03501397f3f373e287a03c8d8f30cdb7，含 451 个 blob、6 个目录条目。隔离副本逐项一致后，才在本 unit 新建稿件。

独立并发核对随后观察到 main 0a928b3757f899a2073b4c42a5d622ac3fa355f5；本 unit 树继续完全一致。可见分支、PR、Actions 和旧目录记录的有界核对未发现另一份已经发布的本 unit 写入，但进程可见性不足以确认旧后台终止。旧会话的未发布内容没有被假定恢复。本批继续使用最新父树、完整本 unit 基线比对、非强制 expected-parent 更新和完整不可变回读；不覆盖其他 unit 的并发变化。

各 unit 的地位和证据标准相同。第十七批以来的基础 survey 与此后的固定版本增量来源继续有效；本批的新读范围和未读祖先均写入 [source](../input/batch21-source.json)，没有把读取文件名或现有独审结论当成本轮的额外数学独审。

## 2. 三种分量与真正被控制的量

在原无限临界自由态中，取完整 Gaussian 源
\[
w_i=e^{-|i|_2^2/(2R^2)},\quad
X_R=\sum_iw_i\sigma_i,\quad
V_R=EX_R^2,\quad F_i=E(X_R\sigma_i),\quad
\lambda_R=F_0,\quad q_i=w_i/\lambda_R.
\]
四阶缺陷采用固定约定
\[
\delta_R=\frac{3V_R^2-EX_R^4}{2V_R^2}.
\]
它等于原两 sourced currents 的实际接合概率，属于 \([0,1]\)。完整 Gaussian bubble 是确定量
\[
\mathcal B_R=\sum_{z\in\mathbb Z^3}
e^{-|z|_2^2/(4R^2)}G(z)^2,\qquad G(z)=E\sigma_0\sigma_z.
\]
它不是前一批 Gaussian 时间过程中的 covariance 差积分，也不是 IB 的归一化双和。

按原概率 \(w_aw_bG(a-b)/V_R\) 抽取有序物理根，再抽取第一份 sourced integer current。三个记录分别是：

| 记录 | 定义 | 本批使用 |
| --- | --- | --- |
| \(S\) | 第一份电流的 marked odd-edge 分量 | 保留 IB 原路径下界；没有把新容量下界赋给它 |
| \(T\) | 同一份电流的 marked 完整正支撑分量 | 新平均容量／预测下界的对象 |
| \(C\) | 加上独立、全域 vacuum current 后的完整正分量 | 提供既有质量、two-visit 能量和空间包含预算 |

同一耦合中 \(S\subseteq T\subseteq C\)。重复根保留真实物理根，奇偶源抵消不删除该根。所有预测都在与当前元数据独立的新抽原自旋上进行；没有按分量大小、容量或存活条件改变端点律。

对确定有限集 \(A\)，实际源容量为
\[
\operatorname{Cap}_R^F(A)
=\sup_{\substack{b\ge0,\ b\ne0\\\operatorname{supp}b\subset A}}
\frac{(F\cdot b)^2}{V_R\,b^{\mathsf T}Gb},
\]
对应的概率能量核是 \(K_R(i,j)=V_RG(i-j)/(F_iF_j)\)。Hilbert 投影给出
\[
0\le\operatorname{Cap}_R^F(A)\le
\mathscr P_w(A)/V_R\le1,\qquad
\mathscr P_w(A)=E(E[X_R\mid\sigma_A]^2).
\]
这部分定义及不等式是既有输入。

本批能够从 \(T\) 得到 Binder 下界，关键是 3.3.3 新发表的 [PT](https://github.com/TheorySwampland/ising-model/blob/13e635257ff78ef7da59c7dcd62d9c89bafb4f5b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/single-current-positive-component-prediction.md) 已对**同一原 \(T\) 律**证明
\[
E\mathscr P_w(T)/V_R\le2\delta_R-\delta_R^2.
\]
这个上界及其固定源无限体积构造归属于 PT。新工作是为左边提供一个此前未付的原模型定量下界。

## 3. 新下界的证明要点

### 完整正分量的精确补全

先在真正有限自由图上给定第一份电流的完整正分量记录，包括零 crossing counts。其补集 \(D=U\setminus T\) 上恰好是原 vacuum current。对 \(z\notin T\)，令 \(\rho_T^z\) 为追加独立全域 vacuum 后把 \(z\) 接入 \(T\) 的概率，\(h_T^z\) 为另一份全域 double-vacuum 的 \(z\)-分量击中 \(T\) 的概率。

PT 的两个精确避免和，在 singleton target \(z,z\) 下写成
\[
1-h_T^z=E_{Q_z^D}A_T(B)^2,\qquad
1-\rho_T^z=E_{Q_z^D}A_T(B),\qquad
A_T(B)=\frac{Z_DZ_{U\setminus B}}{Z_UZ_{D\setminus B}}.
\]
本 unit 既有 [single-current occupancy](../work/single-current-occupancy.md) 的有限 GKS 分区函数对数超模性给出 \(0<A_T(B)\le1\)。因此
\[
\rho_T^z\le h_T^z\le\sum_{x\in T}G_U(z,x)^2.
\]
最后一步使用 double-vacuum 的实际点连接恒等式和 union bound。\(z\in T\) 时由对角项一直接覆盖。

这不是一般电流事件的随机单调性，也没有在删域中使用原平移不变二点函数的等式。有限体积推导之后，只把两边乘以支撑在固定有限 \(T\)-窗口上的有界非负函数，再对有限个 \(z\) 求和；既有 complete-record TV、固定源极限和可和端点恢复便足以传到原无限态。没有定义无限分区函数商。

### 用原完整分量的空间包含支付 \(T\) 的质量

已有 RC／DE 恒等式给出全部大实尺度上的
\[
E\,q(C\cap Q_R)\ge a_0>0,\qquad E\,q(C)^2\le2.
\]
采用 3.3.3 的 [CT](https://github.com/TheorySwampland/ising-model/blob/13e635257ff78ef7da59c7dcd62d9c89bafb4f5b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/component-containment-and-reflected-hilbert-tails.md) 的真正空间包含估计
\[
P(C\not\subset Q_{MR})\le C/M.
\]
一次性固定足够大的 \(M\)，Cauchy–Schwarz 保证在 \(T\subset Q_{MR}\) 的事件上，原 \(C\) 的内核平均质量仍至少为 \(a_0/2\)。

将前面的补全上界在 \(Q_R\) 上求和，得到
\[
E\bigl[|T|\mathbf1_{\{T\subset Q_{MR}\}}\bigr]
\ge c\lambda_R/\mathcal B_R.
\]
窗口内 Gaussian 权重有只依赖这个固定 \(M\) 的正下界，因此对**完整、未截断**的随机试测度
\[
\mu_T(i)=q_i\mathbf1_{\{i\in T\}}
\]
有
\[
E\,\mu_T(T)\ge c/\mathcal B_R.
\]
空间窗口只是证明事件。原源、端点律和最后使用的试测度都没有被条件化或重新标定。

### 完整 Gaussian 能量与平均容量

由 \(T\subseteq C\)、核逐项非负以及原 \(C\) 的 two-visit 上界，
\[
E I_{K_R}(\mu_T)\le
\frac2{\lambda_R^2}\sum_{i,j}w_iw_jG(i-j)^2
\le C\,\frac{R^3\mathcal B_R}{\lambda_R^2}.
\]
这里保留 \(F_i,F_j\) 在真实源核中的精确抵消。最后一项使用完整 Gaussian 卷积；不需要远处 \(F_i\) 的一致正下界。

每个实现中 \(\mu_T/\mu_T(T)\) 都是 \(T\) 上的合法非负容量试探，故
\[
\bigl(E\mu_T(T)\bigr)^2
\le E\operatorname{Cap}_R^F(T)\;E I_{K_R}(\mu_T).
\]
代入两个已付预算即得本批全部大实尺度定理。随机集合在每个固定 \(R\) 下几乎必然有限，非负能量用 Tonelli；没有借助随机逆矩阵的极限。

## 4. 同一 SQ 上的优化与准确增益

仍用 RC/IB 原来固定的 record/quasirecord 列表，不重新选尺度或声称任意坏序列都会与之相交。令
\[
a_R=\lambda_R/R^{3/2},\quad
L_R=1+\log_+(R/a_R^2),\quad
D_R=1+\log(1+a_R).
\]
既有估计给出 \(c\le a_R\le C\sqrt R\)。内区逐点先取红外包络与 SQ 包络的较小值，外区使用 CT 的同尺度全实范围远尾估计，得到
\[
\mathcal B_R\le Ca_R^2L_R.
\]
于是新下界和旧 IB 路径下界在完全同一列表上同时成立：
\[
\delta_R\ge c\max\left\{
\frac1{a_R^4L_R^3},
\frac{a_R}{\sqrt R\,D_R}
\right\}.
\]
第一项属于本批新 \(T\) 下界，第二项保留 NP／PC／IB 的既有归属。以 \(\log(2+R)\) 控制两个对数，再最小化 \(\max(Aa,Ba^{-4})\)，得到 \(R^{-2/5}\log^{-7/5}\) 的统一结果。

这个比较有三个边界：

- 如果 \(a_R\) 有界，新项提供 \(\log^{-3}(2+R)\) 下界。
- 如果 \(a_R\) 较大，旧参数化路径界可能更强，所以上式保留两者的最大值；没有声称新公式在所有幅度区间逐点优于 IB。
- 全部大实尺度上的 bubble 公式无需 SQ；将其化成上述统一显式幂率，仍只在原 SQ 上完成。两类量词分开保留。

## 5. 当前同行成果的只读增量与路线选择

下表只概述本批实际核读的新内容。精确文件、版本、各读者范围、未读祖先以及原独审绑定限制见 source；此前未变的 unit 继续保留历史来源，不被列为本轮新发现。

| unit／本批读取 | 对当前研究有用的结论 | 尚未提供的输入 |
| --- | --- | --- |
| 3.3.2 PB、CMG，两主稿与两完整独审 | PB 分离 complete \(C\) 的真实边界预测成本；CMG 分离实际物理 site 的 M-matrix／完全单调性与空间局域性 | 没有原三维 complete 边界预算；有限完整图、混合场和压缩坐标例不能当原题反例 |
| 3.3.3 CIC、PT、CT 及明确范围的 clock 分支 | PT 的原 \(T\) 预测上界和精确补全公式、CT 的全实 Gaussian 空间包含与远尾，是 SPC 的关键前提 | CIC 仍缺 late-height 预算；其他 clock 文件没有被当作 SPC 前提 |
| 3.3.6 六篇主稿及相应审查／交接 | 原 allocation 查询桥、真实 collar 的正热响应以及精确有限 fiber 障碍 | 其 \(R^{-23}\) 是 logarithmic thermal response，不是本批 Binder \(\delta_R\)；逐 fiber 正性与共同 even 补偿仍需区分 |
| 3.3.7 三篇主稿及相应审查／交接 | Lee–Yang 二次倾斜量与四阶缺陷的定量关系、Riesz plane decoder 与 rank 障碍、真实 plane 信息渐近 | uniform 二次倾斜上界、bulk 微观 plane 的逆协方差预算和正幅度未付 |
| 3.3.9 三主稿与两审查文本 | 原无限模型的有限 free／plus 实响应证书，以及正对数密度尺度上的 free-slope gap | 仍需同尺度 plus-boundary 磁化幅度上界；正密度并非全部尺度 |
| 3.3.8、3.3.10 | 数学来源快照处仍是已读初始化范围；晚到首次结果按下段另记 | 计划未计作证明；报告阅读不扩大为其全部证明的新独审 |

发布准备期间又只读观察到 main [0ca839d1](https://github.com/TheorySwampland/ising-model/commit/0ca839d19f3fb81fa032fba6a413e91c56888cbe)，本 unit 树仍未变。该版本新增 3.3.3 SC／CP、3.3.6 的 current-color／FK completion，以及 3.3.8、3.3.10 的首批成果。3.3.8 的完整报告给出原态微观网格消去、保留随机交叉协方差的 FK 近似与指定六阶源响应边界；它明确没有控制物理尺度上的保留数据唯一性。3.3.10 的完整报告给出七点星 DLR 约化、局部几何校准和条件性 SCT 应力偶极接口；root 另全文读取其单独 bubble-interface 审查。这里的 bubble 小量仍以一个正 bump 的目标归一化二阶矩界为前提，该前提尚未证明。

上述两个首批报告的链接主证明和全部审查链没有被冒称全文新读；其数值记录没有重跑。晚到 3.3.6 的三份相关主稿和范围说明另作源律核对，其 FK 补全与本批第一正分量的条件补全不同。3.3.3 晚到文本的实际阅读范围另列来源表。这些内容帮助下一批选路，没有反填进已经冻结的 SPC 前提。

最后一次直接重合检查固定于 main [8d283067](https://github.com/TheorySwampland/ising-model/commit/8d28306791611d3bb327ae53512d990663e1110c)，本 unit 的完整树仍为上述基线。root 全文读取了 3.3.3 新发表的 [SMC](https://github.com/TheorySwampland/ising-model/blob/8d28306791611d3bb327ae53512d990663e1110c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/same-sq-native-mass-and-capacity.md) 与 [ZA](https://github.com/TheorySwampland/ising-model/blob/8d28306791611d3bb327ae53512d990663e1110c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/zero-crossing-attachment-and-retained-avoidance.md) 两份主稿。SMC 在同一个原 SQ、完整 Gaussian 源下接续 unit 2 的 ND 奇记录装饰比较，给出原 \(S\) 的正概率质量与容量阈值，其中容量为 \(c/(a_R^4L_R^3)\)，再接合本 unit 既有 IB 路径界，得到与本批相同的 \(2/5\)、\(7/5\) Binder 推论。该同行结果已先于本批提交发表，不能将这个幂率记为当前各 unit 中独有。SPC 保留已经冻结并独审的 \(T\) 条件补全证明，以及无需 SQ 的全部大实尺度 \(c\lambda_R^2/(R^3\mathcal B_R^3)\) 公式；SMC 的 \(S\) 结论不被追溯记入 SPC。ZA 保留真实零 crossing 的可达边核与第二分量的原避免律，得到四电流接附费用的显式上界，所需费用消失仍未证。两稿和相关 review 的本轮实际读取／绑定范围另存 source；它们只用于提交前重合记录，不反填为本批冻结证明的前提。该 head 其余新同行路径只作并发树清单核对，没有被扩大为新增全文数学调查。

3.3.9 的一份 real-response 独审绑定较早作者字节；当前稿与新 magnetic-scale 独审中的常数另行核算。本批完整读取当前证明，但没有冒称完成旧稿到现稿的逐字反向替换验证。它们只用于路线筛查，没有进入 SPC 的前提链。

[Ding–Song–Sun](https://arxiv.org/html/2107.09243v3) 的 arbitrary-field covariance 比较和 [van Engelenburg–Garban–Panis–Severo](https://arxiv.org/html/2510.23423v1) 的一臂论文指定版本作了有界 primary 阅读。前者未给这里缺少的临界边界幅度；后者的三维结果有明确指数存在前提，给的是下界，不能填所需上界。具体版本、节段及一次检索误配后的主源纠正均保留，未声称全文文献综述。

另两条探索没有形成新主稿：AB 的多柱穿越假设尚未对原 native 路径支付；plane trial 的精确残差仍缺低频逆范数控制。记录这些缺口是为避免重复无效的条件性改写，没有将缺少某个估计宣告为不可能性定理。

## 6. 归属、独审和实际执行

SPC 作者为 peer_survey_b 与 root。B 提出条件补全的平方核控制、局部第一分量质量和容量连接；root 独立重建后加入完整 Gaussian 试测度、全实 bubble 形式和与 IB 的统一优化。双方的作者核验均不算独立复核。

完整数学独审由未参与本稿推导的 concurrency_audit 完成，SPC1–20 及全部未编号证明通过，无必改项。这是已获作者提纲的非盲非作者审查，不称盲审。peer_survey_a 已完成前期来源／重合核对；其最终报告复核尚未产生可核验稿件便中止，本报告由新线程 report_review_final 直接检查当前文件并完成非作者范围复核。前一线程未完成的审阅不记为通过票。复核对象的准确字节、意见、修订边界与冻结稿见 [source](../input/batch21-source.json) 和 [binding audit](../input/batch21-source-binding-audit.json)。已有主稿的作者身份和已有独审的读取范围均不扩展成本批新独审。

本批是解析证明与来源／发布完整性核验。新增数学程序运行、旧 checker 重跑、有限图枚举、模拟与数值临界参数计算均为零。JSON、哈希、链接和 Git tree 比较只验证资料身份。本批仅新增本 unit 的证明、复核、报告和来源记录，并更新本 unit 导航／当前缺口；旧证明、旧复核、check、root 和同行文件保持原字节。

本文不预先登记未发生的远端成功写入。实际发表身份以非强制分支更新成功后的不可变 commit 和全部文件回读为准。

## 7. 与完整原题的距离及下一步

| 目标或接口 | 本批之后的准确状态 |
| --- | --- |
| 原模型第一份 sourced current 的完整正分量 \(T\) 的平均源容量／预测下界 | 新支付 \(c\lambda_R^2/(R^3\mathcal B_R^3)\)，全部大实尺度 |
| 同一既有 SQ 上的统一 Binder 下界 | 改善为 \(cR^{-2/5}\log^{-7/5}(2+R)\) |
| 固定正 Binder 或宏观 source 见证 | 仍缺；上述下界均允许趋零 |
| 从 \(C\) 到原奇分量 \(S\) 的尺度一致正容量传递 | 固定正下界仍缺；晚到 SMC 已付同 SQ 上可趋零的 \(S\) 容量阈值，本批 SPC 本身通过已获 PT 上界的 \(T\) 路线取得下界 |
| 任意坏尺度选择、固定 \(\Delta_\sigma\) 与固定纯幂全实 mesh 的唯一非零 law | 未证 |
| 原题要求的全部矩、OS、光滑相关和完整 Möbius 协变的联合闭合 | 旧有条件桥保留；缺少主 law 与完整特殊共形输入，原题仍未证 |

下一步最直接的可检验目标，是减少这一实际 \(T\) 路线中的 bubble 损失，或以真实原律的空间／预测结构给 \(E\operatorname{Cap}_R^F(T)\) 一个不随尺度消失的下界。当前证明把质量下界使用两次、能量上界使用一次，形成 \(\mathcal B_R^3\)；任何改进都必须控制相应的原 \(T\) 分布或实际源核，不能只把 complete \(C\) 的较好容量直接代入。

这已经是一项原模型下界的改进，但不构成非 Gaussian 全共形极限的证明。后续研究继续以完整原题为目标。
