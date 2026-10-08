# 第十九批报告的完整非作者范围复核

2026-10-08 17:48 UTC。Unit：Ising 3.3.5。审查者：concurrency_audit。结论：**PASS；对下列冻结报告的数学转述、前提、来源和未完成义务，未发现必改项。** 这是内部、非盲的报告非作者审查，不是外部同行评审。

审查者是 NE 主稿作者，未参与报告的撰写。因此，本审查不能也不被登记为 NE 的独立数学审查；NE 的完整非作者数学审查由 peer_survey_b 单独承担，已正式落盘并全文读入本复核。IB 的完整数学非作者审查由 peer_survey_a 承担。本复核另完整读取 IB 主稿及其审查，独立核对报告所采用的公式、范围和两个随机分量的区别。

## 1. 冻结对象、读取范围与身份

本审查绑定 [output/batch-19.md](../output/batch-19.md) 的最终候选：11,319 bytes、177 LF，SHA256 f4ac7e372d05dcf035f420bcf9c70571423c19e47a0677f887c02abf449e8e70，Git blob 290d2c87c2f6f8de65fcdc28782fc532cb39d70b。已完整读取报告五节及 B19.1–10，并再次核准这些身份。较早的 11,289-byte 候选 33420979… 不是本审查绑定对象；最终版本仅在 B19.1 显式补入 \(F_i=E[X_R\sigma_i]\) 和 \(\lambda_R=F_0\)。曾以精确逆替换核对其余文本相同，随后完整回读最终稿。

以下四个文件均已完整读取，并在本次复核结束前重新计算 bytes、LF、SHA256 与 Git blob：

| 文件 | bytes / LF | SHA256 | Git blob |
| --- | ---: | --- | --- |
| [IB 主稿](mixed-envelope-capacity-bounds.md) | 14,273 / 239 | eda20dfa5792e0ac75a8f9ed84056b2dcac4315dbac68c97f21ec7d481390c73 | fae51cf77c23b866f732ae2cbf0a3a7ba0048a0b |
| [IB 完整独审](review-mixed-envelope-capacity-bounds.md) | 16,135 / 140 | 07dc79f866a67902b29d4e53e1b0601b2f7a78a450d07e76cf817ea9e3b8359d | 31de650a54d22a1bbcdac7987c1af8452b27905d |
| [NE 主稿](native-late-entropy-source-separation.md) | 22,431 / 449 | c5d3187c9ccc389ed6d44b02d894931c7bf576a1986b23da9500dce71ebecd3c | abd0191be522147fce6f2a3a04bdc6153f17d2f0 |
| [NE 完整独审](review-native-late-entropy-source-separation.md) | 11,056 / 95 | de7ff9f2b4558c4cd8a74fd1346020d6a87af0a42e7bf4b139e30b5d9d58ecbc | 6fa568e628b8a00cc8d88b1c6a70c94038803da9 |

IB 独审对 IB1–20 为 PASS；NE 独审对 NE1–19 为 PASS，均没有未解决的必改项。IB 审查者曾为既有 RC 作者，NE 审查者曾参与既有 FNC/NPG；两个审查文件均披露其旧输入作者身份，并没有把旧输入当成本轮重新取得的独立祖先审查。本报告复核不扩大这些读取范围。

已发表输入的共同固定快照为 d6e49bf6cbf0a49368a5a4377ae7918d8b62261c。本轮还读了 root 保存的 batch18 全文回读记录，并核对 batch19 基线文件的 main、root、research、owned 身份与未截断标记；这属于本地保存材料的读取，不能替代提交前新的远端 ref/tree 核验。本复核没有重新遍历 peer 全仓，也没有重新读取主稿列出的每一篇外部原始论文。主稿和各自独审对直接来源与祖先引用的区别仍然有效。

## 2. IB 在报告中的公式、law 与前提

报告 B19.1 使用的 \(w_R,X_R,V_R,F_i,\lambda_R,\delta_R,a_R\) 与 IB 完全相同。B19.2 是 IB14 的原 native Binder 下界，依赖既有同一 SQ 的红外与壳计数输入，不假设 \(\delta_R\to0\)，也不假设 \(G\) 有两侧纯幂。原路径容量接口仍来自 3.3.2 NP 和 3.3.4 PC；报告没有把路径、端点分离事件或有限图 native capacity inequality 重新登记为本批首创。

对 B19.8，审查直接核对 IB8 的混合求和。令转折距离为常数倍 \(a_R^2\)，小于该距离的部分用 \(j^{-1}\) 给调和和，大于它的部分用 \(a_Rj^{-3/2}\) 给有界尾。因此
\[
 1+\sum_{j\le cR}\min\{C_1/j,C_2a_Rj^{-3/2}\}
 \le C[1+\log(1+a_R)].
\]
转折距离小于一或大于求和上限时，分别由全尾界或截断调和和处理；对角项由前面的常数一保留。这确实改善 PC 原来的
\(\min\{\log(2+R),1+a_R^{2/3}\}\) 分母。固定 SQ 上 \(a_R\ge c>0\) 又使 \(a_R/[1+\log(1+a_R)]\) 有正下界，所以报告所说仍保留 \(cR^{-1/2}\) floor 正确。该 floor 随尺度消失，不能被写成固定正 Binder 幅度。

原 native 路径的两点先在 \(B_{2R}\) 中，实际相距可达 \(4R\)。IB4 使用既有 SQ 的记录定义把局部包络支付到 \(4R\)，IB11 随后才以实际距离不小于径向标签差来比较能量；不是把只知有限范围的 \(G\) 上界擅自延伸到全部空间。IB14 保留先固定 \(R\)、有限源与自由外盒 passage 的顺序。报告对此作了正确压缩，未宣称已有跨尺度一致的全空间连通分量定位。

B19.3 是 complete sourced-plus-vacuum 分量 \(C\) 的结论。IB15 的正质量事件与 IB16–18 的实际试测度能量估计，给同一个原 law 下的固定正概率容量门槛
\[
 \operatorname{Cap}_R^F(C\cap B_R)
 \ge \frac{c}{1+\log_+(R^4/\lambda_R^2)}.
\]
这里的常数概率来自质量二阶矩与能量 Markov 估计的交集，并不要求两个事件独立。它既不是原单条 sourced odd 记录 \(S\) 的下界，也没有证明 \(C\) 与 \(S\) 的容量可互换。报告第一节和缺口表均正确保留该区别。

B19.9 中 \(R/a_R^2=R^4/\lambda_R^2\)，其三维壳计数与 IB17 一致。\(r=0\) 的写法把对角预算收入同一个求和；由于同 SQ 已有 \(a_R\ge c>0\)，这与 IB 显式保留的固定对角项只差统一常数。它不要求额外的 \(a_R\to\infty\)。报告只给 bubble 上界，没有把这个上界当作 bubble 实际发散的证明。

B19.10 是 IB19–20 采用 3.3.4 SR 两次访问 sandwich 的明确推论。试测度仍是
\(\mu_i=q_i1_{\{i\in C\cap B_R\}}\)，能量核仍是 \(V_RG(i-j)/(F_iF_j)\)，因而
\[
 \tfrac12\mathfrak B_R\le E_{\mathcal Q_R}\mathcal E_R^F(\mu)
 \le\mathfrak B_R
\]
中两个常数和所有归一因子均一致。下界约束这一指定试测度的平均能量；它不是对所有依 current 自适应选择的试测度取最优后的下界。报告对该诊断和未解决的优化余地有明确说明。

## 3. NE 的报告转述与独审接口

报告中的 \(U,S\) 是原有 sourced current metadata 与其 odd native 记录；它们联合独立于新的原自旋和 Brownian 噪声。\(A_R=S\cap B_{b_0R}\) 中的 \(b_0>1\) 是 NE 先固定的大窗口常数，并非未经证明地取 \(b_0=2\)。报告没有按容量、相交、信息或 query loss 重新抽样这个集合，也没有把 \(S\) 换为加 vacuum 的 \(C\)。

NE 把 \(U\) 单独列在条件中，报告把它并入 Gaussian filtration。独立性保证
\[
 E(\sigma_i\mid\mathcal G_t,U)=E(\sigma_i\mid\mathcal G_t),\qquad
 \operatorname{Cov}(F_R,\sigma_i\mid\mathcal G_t,U)
 =\operatorname{Cov}(F_R,\sigma_i\mid\mathcal G_t).
\]
所以两种写法的 baseline means、covariances、MMSE 及条件熵均对应一致。这里的独立性是完整 \(U\) 与 fresh spin/noise 的联合独立性，不是仅有某一对边缘量独立。

B19.5 准确对应 NE4 第一行和 NE13：被观测硬 pattern 有限，所有坐标的 \(q_i=w_i/\lambda_R>0\)，最终 Gaussian 观察恢复该 pattern；trace 的剩余全时间积分等于两倍剩余条件熵。报告没有将这个 trace 改写为目标 \(F_R\) 的 covariance 差平方积分。

报告第三节对新条件熵步骤的说明忠实于 NE9–12。给定其他全部 spins 后，一点原 Gibbs 场有界于 \(6\beta_c\)，其 Gaussian 路径的 spin-dependent likelihood 仅通过本站终点进入，附加场为 \(\sqrt{q_i}Y_i(\lambda_R)\)。由于 \(\lambda_Rq_i=w_i\le1\)，在原生成空间中噪声有统一正概率落入有界区间，产生每点统一正条件熵。熵链式公式继续条件于其余 spins 的方向是下界；不需要这些点独立，也不需要所有点的噪声好事件同时发生。事件与 geometry 的独立性仅在原 law 下使用，报告没有把它说成条件于已知 Gaussian 输出之后仍然独立。

既有端点分离与径向路径给 \(E|A_R|\ge cR\)，不要求 \(A_R\) 本身连通。该路径与原概率事件归属于 PC23–27，附带的径向 Riesz 机制也不是本批首创。新的原模型量级组合是 \(t=\lambda_R\) 之后仍有 \(cR\) 微观熵，同时源响应尾已经受 \(O(\lambda_R^{-1})\) 控制。

B19.6–7 分别对应 NE15–16。估计器的噪声方差准确为 \(\lambda_RW_R/(V_Rt)\le K_0/t\)。在两个各自的 filtration 内分别应用 Itô 等距与 Doob，先与共同终值 \(F_R\) 比较，再比较两条过程，得到常数 \(4\) 与 \(36\)。不要求两条 posterior 的差在同一个 filtration 中为鞅。每个固定 \(R\) 的每个有限 \(T>0\) 均有此界，故取 \(T=\lambda_R\) 合法；并没有把一个只在固定 \(T\) 已知的跨尺度极限偷换为随 \(R\) 增长的时间窗。

NE 的正式独审已经独立重建以上条件熵、单点场、观察窗 passage、终点恢复及两个尾常数。它还独立检查 NE18–19 的子记录全过程推论：先用逐时投影取得 \(J_A\le J_S\)，再在子记录自己的真实 SDE 中使用明确的 GN/DSS 条件协方差输入。报告没有将逐时塔性质直接移过 \(E\sup_t\)，也没有把单独 FKG 当作全部强协方差上界。报告只把该结果列为同 SQ、附加 \(\delta_R\to0\) 与既有质量 law 输入下的条件推论；无条件晚尾主结论不依赖它。

以上是报告与作者稿、正式独审之间的核对。由于本审查者为 NE 作者，本节不能作为对 NE 的第二份独立数学认证；其完整非作者认证的精确身份是第一节的 peer_survey_b 审查。

## 4. 原问题、来源和研究范围

报告没有宣称找到任意坏尺度都能保留小缺陷的同 SQ 选择，也没有宣称当前同 SQ 上存在 \(\delta_R\to0\) 分支。晚尾 trace/source 分离不要求这个分支存在，所以不能反过来视为已产生原题的高斯反例。它也不排除早期时间的正宏观增益，不把 loss-weighted query number、桥端距离或实际空间扫描半径混为 Gaussian time。

原 native 与 complete 分量的容量层级、有限图与实际临界格点的区别、同 SQ 与全部实尺度的区别均有明确保留。报告的 gap 表仍列出固定 \(\Delta,c\) 的全 mesh law、严格非高斯幅度和全部 admissible 有限 Möbius 变换的未付款项。本批定量下界不足以关闭这些义务。

报告对 3.3.2 PH 的来源边界也正确：其 \(a_R\to\infty\) 结论带有实际平面输出的 covariance-matched Gaussian \(\chi^2\) 收敛前提，不能仅由 bulk \(\delta_R\to0\) 代入。IB 并未采用 PH 来加强自身结论。本复核没有新读 PH 全文；这里核对的是报告与 IB 已登记来源界限的一致性，不能据此登记为对 PH 的新独立审查。

报告列明 root 与 peer_survey_b 为 IB 两部分作者、concurrency_audit 为 NE 作者，以及相应非作者审查分工。先有 NP/PC 路径、RC 原质量/能量、SR 两访 sandwich、TI entropy identity 与 NPG 源尾均保持原归属。未把较晚发现或本轮重新组合误称为那些旧机制首次发表。

## 5. 行政材料和提交前门控

已全文读 root 保存的第十八批回读记录。该记录注明成功非强制更新至 d6e49bf6cbf0a49368a5a4377ae7918d8b62261c、root tree fe765b58993635746035740807f8045729a0649e、owned tree 8eded43abf746aeb45aece23b57a35160f67cb02，以及 435 个文件、完整未截断 owned tree 和三份关键原文逐项相等。报告对这次已发生回读的转述一致。当前报告未预先声称 batch19 的 commit 创建、main 更新或最终全文回读已经成功。

报告把 17:36:02 UTC 的公开 main/root 观察明确归于 peer_survey_b。本审查没有再执行一次同样的远端读取，因此不将自己列为该次 API 观察者；也不把保存的旧基线当作提交时当前 main。报告对此后可能发生的并发变化保留了新的 expected-parent 和完整 owned tree 门控。

“旧后台未证明终止、旧未发布内容未恢复”的边界仍明确保留。公开分支或树没有变化，只能认证当时可见 ref 的状态，不能证明不可见后台停止。报告没有用本次资料完整性审查替代同 unit 写入安全检查，也没有以任何 peer unit 的优先级压过来源与证明判断。

本审查只新增当前审查文件，没有修改作者稿、报告、peer 文件或导航，也没有发送外部消息或运行数学枚举、模拟、旧 checker。所执行的哈希、bytes/LF 和链接检查属于资料完整性核对。根代理仍负责生成最终 source manifest、核对五个获准导航及新增文件的具体范围、检查最新候选树和执行 CAS；本审查不预先认证这些尚未完成的步骤。

报告链接的 input/batch19-source.json 将在审查身份齐备后由 root 生成。本审查 PASS 针对已冻结报告和数学材料的范围与转述，不宣称这个尚待整合的 manifest 已完成散列闭合。若只有 manifest 与发布回执随后按真实结果补齐，不改变上述冻结数学或报告内容，无需将该例行绑定计为新的数学审查。

**最终结论：冻结报告与两篇冻结主稿及各自正式非作者审查一致；未发现需要修改报告或作者数学的项。原始非高斯共形全标度极限问题仍未解决，提交成功本身不会改变这一状态。**
