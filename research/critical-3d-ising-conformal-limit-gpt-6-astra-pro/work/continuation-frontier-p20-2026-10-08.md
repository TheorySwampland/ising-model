# P20：原始 NS 几何推进与正均值缺口复盘

Ising 3.3.1，2026-10-08 UTC。本文是根代理对本批证明、只读同行增量及下一原始估计的整合。两篇新数学正文分别为 [TG1–TG41](ns-source-domain-confinement.md) 和 [RG1–RG14](ns-residual-positive-transport.md)；其最终字节、完整独立非作者审稿和参与者交叉核查由各自 source record 绑定。本文没有把导航调查当作新的完整定理采用。

## 1. 原题与已经完成的只读调查

原始 [problem.md](../input/problem.md) 保持不变：在无限体积 free、零场、单位最近邻三维临界 Ising 状态中，寻找固定的 \(c>0\)、\(1/2<\Delta_\sigma<1\)，使
\[
\Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_{x\in\mathbb Z^3}\sigma_xf(ax)
\]
沿全部实 \(a\downarrow0\) 在 \(\mathcal S'(\mathbb R^3)\) 中收敛、全部实 Schwartz 混合矩收敛，并得到非高斯、完整标量 OS、光滑离对角矩函数和完整 Möbius 共变性，包含特殊共形变换及规定的二点归一化。

[P17 八 unit 调查](continuation-frontier-p17-2026-10-08.md) 已在 `82493f8bc3a68db1e1cbff2ad6d7195f9ac1cb04` 先只读完成；其读过的正文、局部读取和继承 primary 输入均有独立记录。各 unit 地位平等，编号、标题、发表先后和 PASS 标签均不是数学前提。本批接续核对 P19 回执 `ed9e6079d41244d6b6ecc1661a7c5422d2524a10` 到初始远端 `abf09d168d5298ae104856db224b277600235935` 的真实树差异：94 个变化路径，零删除，分布为 defect 69、3.3.2 12、3.3.3 13；3.3.1 未变。没有把这份固定树观察描述成对未来 main 的判断。

本批只读增量共选择 28 个精确对象。其 [完整审计](../input/peer-audits/p20-peer-delta-review.md.txt) 和 [身份清单](../input/peer-audits/p20-peer-source-identity.json) 保留真实阅读范围和固定提交。根完整阅读审计正文并核对全部对象与固定树的 SHA；这不等于根重新阅读了审计涉及的每篇同行原稿。

| 增量 | 已读结果 | 对当前原始问题的限制 |
| --- | --- | --- |
| defect 空间 parity 响应 | 精确局部响应分解、全空间 \(\ell^3\) 上预算、原混合源对的正锚 | 远源对到实际 collar 的传递仍缺失；没有 NS 实际残图均值 |
| defect 查询成本 | 原四源 charged-flow 的全窗口 retained cost 至少占实际 entropy 项的固定比例；退还余项另行变小 | 完整 retained cost 不能记作 \(o(S)\)；该 law 及其 deficit 分母不同于原 NS |
| defect site parity / score | 四个 vacuum 副本的 site parity 全实尺度白噪声极限；匹配 vacuum law 的局部 score 近似 | 不是原始单副本 spin field；源倾斜、collar 传递及 NS 预测需要独立桥梁 |
| 3.3.2 native 余项 | 精确 single-even 余项与原 native 质量的双边常数比较，在完整 cubic 图上支付短环注入 | 余项的增长下界仍未证；NS 残图可能删掉短环，且原始 law 不同 |
| 3.3.3 恢复 | 未编号恢复记录，最后完整数学批仍为其第 67 批 | 不可取得的作者正文不从恢复摘要重建，不当作新定理 |

旧 defect `smooth-bulk-allocation.md` 的完整 old/new diff 仅增加一个导航段。五个历史 source record 因而重定位至本 unit 的 [精确旧字节档案](../input/peer-audits/p20-smooth-bulk-allocation-historical.md.txt)。旧 blob `48198d0e86364ef8c23ef8ec5c84163752fdbd06`、原 `047b2744f581ba861fe41424c559588792a20d72` 引用、证明和阅读历史均保留；新指针指向的结果没有借此采用。任何同行文件都没有修改。

## 2. P20 的直接原始法结果

记 \(Q_L\) 为原 Gaussian 两独立 ordered pair 的共同两色 parity 停止法，\(H_\alpha\) 为实际删去全部查询边后的图；\(A_\pm\) 是 exposed physical cores。标记端点可以在查询前确定一个有限域。对两个不交的确定域，TG4–TG7 证明零查询边界奇活动恰等于两个 exposed cores 各自留在指定域，并给出
\[
E_{Q_t^{a,b,c,d}}[\mathbf1_{\rm Conf}\rho_B^2]
=\frac{G_{G[S_-]}(a,b)G_{G[S_+]}(c,d)}{G_G(a,b)G_G(c,d)},\qquad\rho_B\ge1.
\]
每一个硬切只动有限边集，先固定源尺度、端点、有限边集并完成临界 passage，再取硬切端点。未查询的 vacuum parity 仍可能越过域边界；公式中的 confinement 只指真实已暴露核心。

这一步允许在原来的四源权重下求和时，先消掉相关分母。对预先声明的有限域族，令
\[
K(a,b)=\sum_{S\in\mathscr F_{a,b}}G_{G[S]}(a,b).
\]
TG36–TG38 给出
\[
Q_w(A_-\in\mathscr F_{a,b},\ {m unjoined})
\le\frac{1}{V_w}\sum_{a,b}w_aw_bK(a,b).
\]
若核的 row/column Schur 常数有限，右侧至多为该常数乘 \(\|w\|_2^2/V_w\)。对两个核心，双域比较给出相应的平方界。计数族及源端点求和使用非负 Tonelli，不对增长硬切的似然作未证明的一致有界假设。

一个完全支付的例子是 ambient induced paths，路径长 \(n\le(16/15)|a-b|_1\)。TG39–TG41 用精确路径相关 \(t^n\)、全部路径计数及已证明的 \(t=\tanh\beta_c<13/50\)，得到
\[
Q_L(\mathsf P_-\cup\mathsf P_+)
\le2K_*\frac{\|w_L\|_2^2}{V_L},\qquad
Q_L(\mathsf P_-\cap\mathsf P_+)
\le K_*^2\left(\frac{\|w_L\|_2^2}{V_L}\right)^2,
\]
其中 \(K_*=8/(1-\lambda)<\infty\)、\(\lambda=(27t/8)8^{1/32}<1\)。这里 \(\mathsf P_\pm\) 包含 unjoined 条件；没有给 joined 记录虚设两个分离核心。原 Gaussian 固定移位自相关比趋于一，实际临界 susceptibility 发散，故 \(V_L/\|w_L\|_2^2\to\infty\) 沿全部实 \(L\to\infty\)。该排除无需 small-defect 或 regular-scale 前提。

环境诱导图为 path 是必要条件：若有 chord，就不能使用 \(t^n\)。该结论也不排除较大核心仅仅包含一条这样的路径。TG15–TG26 另有正宽 tube 的切集和 \(9r\) 距离估计，其 regular-scale、族大小及单核心版本的 \(\delta_Lp^{-9r}\) 成本均保留，不能混入上述全实尺度断言。

## 3. 实际残图传输：可用下界与方法边界

RG1–RG5 直接在同一实际 \(H\) 上使用两次 GKS，构造非负端口权重。若每侧所选 bulk 权重都能沿不超过 \(r\) 条 surviving edges 到达相应 active pool，则
\[
r_+(H;D_-,D_+)\ge t^{8r}\operatorname{Corr}_H(f,g)^2.
\]
令 \(f_\alpha,g_\alpha\le w_L\) 是两个固定 bulk 窗口内满足此距离条件的随机 masks，并只在 \({\rm Far}=\{d_\alpha\ge3\}\) 上计入；定义
\[
K_r=E_{Q_L}\!\left[\mathbf1_{\rm Far}\frac{C_G(f_\alpha,g_\alpha)}{V_L}\right].
\]
P17 的删边预算逐记录覆盖这些非负随机 masks，P19 的 padding 常数随后给出 RG10–RG11：
\[
K_r\le2\delta_L-s_2+
\frac{t^{-4r}}p\sqrt{2(\delta_L-p^2q_{\rm near})},
\qquad
\delta_L\ge\frac{p^2t^{8r}}8K_r^2,
\]
其中 \(p=t^2\)、\(q_{\rm near}=Q_L(d_\alpha\le2)\)、\(s_2\ge\delta_L^2\)。这保留原始法、原始 \(V_L\)、近远分支和全部 padding 因子。

在既有共同 regular class 上，\(K_r\) 控制两个 residual \(r\)-邻域体积分数乘积的平均。\(\delta_L\to0\) 因而迫使该联合体积平均在固定 \(r\) 下趋零；它没有证明联合体积平均为正。正容量细集可以有趋零的固定半径体积分数，故不能把这一强充分条件当作当前容量路线必须成立的几何命题。

RG13–RG14 还定位了直接扩散锚点的损耗：若 bulk 和同侧所有锚点都相隔 \(cL\)，则 RG4 的特定逐项 GKS 下证书至多 \(O(L^{-8})\)，不因增大 row mass 或锚点数量而改善。该上界只限制这个下证书，既不限制实际 \(r_+\)，也不限制完整预测。改用真正的协方差能量估计仍可能更强。

## 4. 两个辅助批次之后的原始缺口复盘

ENTRY 要求两个 auxiliary-only 批次后重新判断原始阻断。P18、P19 给出了可检验接口和合法记录机制，均没有正原始幅度；P20 因而直接进入原始法下的核心几何和 source averaging，而没有再制作小图反例。完整批次得到一整类随机核心事件的全尺度排除，并厘清实际残图上的传输成本；仍然没有关闭原始阻断。

当前保留一个 active route：
\[
\liminf_L E_{Q_L}\!\left[
\mathbf1_{\rm Far}r_+(H_\alpha;D_-(\alpha),D_+(\alpha))
\right]>0,
\]
或强度足够的原始非高斯下证书。P18 的联合 full-kernel capacity / actual-H retention 量 \(B_L\) 仍是另一个充分接口；未证明它与该 active-pool 均值等价。

下一研究判断须支付以下具体缺口之一：在原记录的两核心上构造具有临界尺度低能量的非负测度，并联合控制这些同一测度在 \(H_\alpha\) 中的跨侧协方差；或证明某个覆盖所有相关低容量坏核心的确定域族，其**受限二点相关加权的完整覆盖成本**在原源平均下足够小，再另付实际残图保留成本。使用 TG36 时须让核心顶点集本身成为域族成员；若仅知道核心包含在较大域内，还要另证 partner 避开整个域或支付相应 near 成本。TG36 的有限 Schur 常数不是所有低容量集合已具备的性质。没有完整覆盖及保留估计时，不继续把更多固定形状、路径伸长常数或短程密度条件当作正均值进展。

原始 Gaussian 的全实尺度 path 排除不构成全实尺度 Binder 正性。即使后续仅在共同 regular class 上得到正预测均值，仍要另证与原固定幂全场、全部矩或全尺度的兼容转移。唯一 challenger 继续为 unchanged-reference 的 dense contact-count entropy；其原 \(q_k\) 分母和 limit order 不变。ordinary-fold \(\Gamma\)、native 余项及其它已有工具保留为背景，不另开第二 active route。

| 原始义务 | P20 后状态 |
| --- | --- |
| O1 固定幂、固定振幅 | open；\(1/2<\Delta_\sigma<3/4\) 仍仅为目标存在时的必要限制 |
| O2 无子列全场及全部混合矩 | open；规范化 tangents 不给唯一固定幂 full limit |
| O3 非高斯 | open；正原始 active-pool / fourth amplitude 尚未证明 |
| O4 指定最终场的完整 OS | open；已有 tangent 结构不能代替不存在的最终场构造 |
| O5 完整共形层级 | open；特殊共形共变仍未建立 |

## 5. 证据边界

TG 的有限硬切、源平均相消、域族核、路径计数与 Gaussian 自相关均为正文中的解析证明。完整非作者审阅与带贡献身份的交叉审阅分开登记；根参与 TG30–TG38，因而根复核不冒充另一次非作者发现。RG 有独立完整非作者审阅。没有运行新的小图枚举，继承的 1,024 项有理临界常数证书也没有被描述成本批重跑。

根额外直接打开 Duminil-Copin–Panis `arXiv:2404.05700v2` 的模型、Theorem 1.8 及完整短证明，并查看 FSS 1976 原 PDF 的有限模型约定与 Theorem 3.1 (3.1)–(3.3)。这些是有限范围的 primary 核读；DCP 的全部先行主定理、FSS 的整篇红外证明及历史祖先不因本次打开而成为新的完整审计。已引用证明和来源的每一项假设继续保留。本文不自证未来的提交、ref 移动或逐文件读回；操作事实另列于本批发布回执。
