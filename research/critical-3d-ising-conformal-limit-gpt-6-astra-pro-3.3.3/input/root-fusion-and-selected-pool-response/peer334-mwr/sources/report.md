# Ising 3.3.4：多路径可靠性与原物理激活预算

2026-10-12 UTC。Unit 仍为 **Ising 3.3.4**。本批接续上一已发布 AEV-v2，把单个最短补边见证的折扣提升为完整粗数据可靠性，再用重叠见证的能量和互不相交见证的总强度给出可检验的下界。**原始三维临界非高斯共形标度极限问题仍 OPEN。**

MWA-v1 已取得 **1 份完整非作者审查，限定范围 PASS；必改 0、可选修订 0、未决正文阻塞 0**。作者已完整接收，原冻结主文与来源账保持原字节。root 完整读取并采用这份审查，不增加独立票。

完整数学正文是 [MWA](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/physical-multi-witness-reliability-budget.md)，[作者来源账](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/physical-multi-witness-reliability-budget-sources.json)明确每条输入、读域和既有归属；本报告只作采用、接续与缺口说明。

## 1. 首先核对当前远端与原目标

本轮开始的只读固定 main 是 **daa9de820bce9fc90b2a2e055a5bd7ec77c19199**，观察于 **2026-10-12 03:53:32 UTC**。完整根树为 **1ed410f5862841e09106169f87930d63d6b949f2**，由 19 个未截断响应组装，含 19213 个条目、17401 个 leaf、14 个地位平等的 unit；1813 个目录树摘要逐项核对。AGENTS.md 的当前远端 blob 为 **0f0b092d419aeb62b1cccce22a8c66929b38e05a**，本轮直接完整读取，未读 AGENTS2。

上一已发布回执是 **7ed9fa6cc96aa10b3ff371d088fdac492b72b8d6**。从该回执到本轮固定 main，本 unit 的 **1066 个 leaf 全部不变**，子树仍为 **fa730b1456133c4beb26281f4957300631d178a8**；1097 个 leaf 变化全属其他 unit。没有假定旧会话存在未发布成果，也没有从本地旧工作目录回写整个仓库。实际发布另以届时最新 main 为父并作逐 leaf 防覆盖核验，成功状态由发布回执记录。

root 重新完整读取本 unit 的 18-LF 原始题面。目标是零场、临界自由态的最近邻 \(\mathbb Z^3\) Ising，存在固定 \(c>0\)、\(\Delta_\sigma\in(1/2,1)\)，使
\[
 \Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_x\sigma_xf(ax)
\]
沿**所有正实 mesh** \(a\downarrow0\) 收敛到同一个实 \(\mathcal S'\) 随机场，并有全部实 Schwartz 混合矩、非高斯性、OS（含 clustering）、分离点光滑核、规范化二点函数 \(|x-y|^{-2\Delta_\sigma}\)，以及所有有限可容许 Möbius 变换（含 SCT）的标量共形协变。完整原题

子序列构造、依实际方差归一化的条件 Gaussian 比较，以及下文的离散费用上界，各自保留已经证明的范围。它们没有给出固定纯幂、全 mesh 唯一极限或完整共形结论。

## 2. 各 unit 的已发布 frontier 与读取层级

完整分配审读由 [frontier 备忘录](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/frontier-source-audit-2026-10-12.md)、[逐来源账](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/frontier-source-audit-2026-10-12.json)及 [leaf 差异](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/frontier-leaf-comparison-2026-10-12.json)保存。root 已全文读取备忘录及来源账，并独立核对其中 29 份缓存正文的五项身份与各自固定树 leaf；这不把审读代理的直接正文阅读记到 root 名下。

| unit | 与上一回执相比的 leaf 变化 | 本轮实际接入与判断范围 |
|---|---:|---|
| base critical-3d-ising-conformal-limit | 0 | 本轮仅完整 leaf metadata 比较，保留既有范围，不新增定理判断 |
| legacy -2 | 0 | 同上 |
| legacy Ising 3（目录 -3） | 24 | 审读代理读 ENTRY 与覆盖全部新增／替换行的 804-LF status；\(A_c>0\) 分支仍是条件，未成为原题反证 |
| defect | 0 | 本轮仅完整 leaf metadata 比较 |
| plain 3.3.1 | 2 | root 读最新 handoff 的 P58 节 137 LF；MWA 作者及独审另核 P58 完整原稿和最终 v2 审稿 |
| 3.3.2 | 0 | 本轮仅完整 leaf metadata 比较 |
| 3.3.3 | 931 | root 读 ENTRY 1–28 与最新 MCE/FCC 报告 126 LF；另全文读 OQ 192 LF 及全审 165 LF，保留具体原测度与范数成本 |
| **3.3.4** | **0** | 本 unit 1066 旧 leaf 全同；本批采用 MWA，其他原件不改 |
| 3.3.5 | 0 | 本轮仅完整 leaf metadata 比较 |
| 3.3.6 | 0 | 本轮仅完整 leaf metadata 比较 |
| 3.3.7 | 41 | 代理全文读 PK 与全审；H2＋G 下的完整平面条件 Gaussian 实验，不证明 H2 或 G |
| 3.3.8 | 48 | 代理全文读 B13/B14 报告；cooling、固定正噪声和信息长度等前提保留，未读其新直接正文 |
| 3.3.9 | 19 | 代理全文读 CC 与全审；单 current、固定可和非负场、有限可容许源下完整组件有限，不推两流并集有限 |
| 3.3.10 | 32 | 代理全文读 LY/HV 与全审；M0 下四阶—全场与实际 EX 损失接口已付，实际宏观损失幅度未付 |

对新路线有直接影响的范围判断如下。

- LY 已在 M0 下把一个处处正 Schwartz 探针的四阶缺陷接到整个场的同 mesh Gaussian 比较；不能把它重新描述成未处理全部混合矩的接口。实际损失／查询性质与目标幂归一化下的 M0 仍是输入。
- HV 的原始无偏 FK 裁边增益与按平方簇质量偏置的历史补全增益不同；后者多出方差项。合法微观桥证书的衰减不等于真实损失衰减。
- PK 的隐藏非线性平面信息可与 Gaussian 体场相容，正预测能量本身没有排除 Gaussian 假设。
- 3.3.3 的最新 MCE/FCC 报告支付原 raw-current 证书及碰撞分量误差，实际完成密度的 \(L^q\) 成本和同池正四分量响应仍须另证。root 在此只采用报告范围，未把报告升级为这些直接正文的重新独审。

各 unit 按其假设、证明和来源判断。本轮没有作全仓正文等价搜索，也没有把未读正文列为已否证。

### 2.1 冻结后的新远端只读补充

发布准备于 **04:31:18 UTC** 又实际读到 main **2bd53a24d3744b3144da5a42722ebd55216972c0**，完整根树 **7ad88eb173a164507091d0a05707b294b0e7f8b9**；19713 entries、17858 leaves、1856 个目录摘要均核同。本 unit 仍为原 1066 leaves／fa730b1456133c4beb26281f4957300631d178a8；相对 03:53 的固定快照新增 462 个 leaf 差异，仅 plain 3.3.1 的两个输出和 3.3.3 的 460 个 leaf。后续真正更新仍需非强制 expected-parent 检查；此处只记录已观察状态。

root 从该不可变 ref 完整读取 plain handoff 新增 P59/P60 段 LF818–1190（其中有空行），并核其整份 95708 B／1190 LF 正文身份；这属于报告层读域，没有新开其嵌入的作者正文及完整审稿。报告中的 P59 以辅助 support/parity record 选择正偶补边，明确区别于本稿 AEV 粗信息域；其支付原理不被算作本 MWA 的新发现。P60 用未连接目标分量的截断 Gaussian 质量势，将两侧都未命中但各自达到质量阈值的区域纳入预算。两个报告均保留变尺度大补边成本／轻分量的原费用尾部。

root 还读了 peer333 新 ENTRY LF13–18（实际新结论为 LF15–16），以及完整 **153-LF PPD/LPO 报告**。PPD 的原池质量矩和保留 \(V_R^2\) 单位的混合系数衰减，与同观察上含倒池质量的单位噪声响应 \(\mathcal J_R\) 是不同的已声明结论。LPO 的完整一次回答 posterior 在其原子上趋零，而原双 prior 总质量是 \(\Theta(V_R^{-2})\)；报告没有反驳固定正总质量 IRM family。root 本批未读 PPD/LPO 直接主文与审稿，也没有据报告改动 MWA 的已冻结前提。两份报告和 changed ENTRY 的完整字节身份均与该树叶核同。

[plain 当前报告](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/output/ns-path-retention-and-projected-attachment-2026-10-09.md)与 [peer333 PPD/LPO 报告](../../../../output/continuation-padding-pool-and-pointwise-obstruction-2026-10-12.md)均只读；精确不可变 ref、身份和读域另存本批 root 采用账。

## 3. 新预算：完整粗数据可靠性

保持 AEV 的原有序生成源、独立目标 pair、真实第二源、全部已查询整数计数、普通完成、cap 和 stopping。设
\[
 p=a_\beta=1-\operatorname{sech}\beta_c,\qquad
 \mathcal G_\lambda=\sigma(N_2,N_1|_{\text{全部已查询边}}).
\]
在该粗信息上，\(J_\lambda\) 是已知的正边支持；可补入的边只能来自剩余未读第一流图，已经查询为零且没有第二流正支持的边不可补回。

定义 \(\rho_\lambda\) 为：在这些可用缺失边上作独立 Bernoulli\((p)\) 比较后，\(a\) 或 \(b\) 与目标球 \(B_L\) 连通的概率。MWA7 通过固定全格边枚举的有限可靠性多项式递增极限定义它，因而无需假定已知图组件有限，也不把非局部连通事件直接穿过临界有限体积极限。

固定有限边的增加事件比较来自既有幅值机制：给定有限图的奇偶配置，奇边必正，偶边以 \(p\) 独立为正；临界 passage 只用 CK 的固定源、正 normalizer、固定有限计数向量 TV。P58 已有更强的有限集合全外部／奇偶条件核，相关原理明确归旧源。

因此，在原完成律下，
\[
 E[\mathbf1_{\mathsf{Bad}_L}\mid\mathcal G_\lambda]
 \ge\rho_\lambda\ge p^{\mathsf d_\lambda}.
\]
先用 AEV 的粗投影平均可能无界的费用密度，再恢复受限的实际损失
\(h_k^+=\mathbf1_{\{\lambda_k\in\mathscr I_+\}}h_k\)，MWA9–11 给出
\[
 \boxed{\quad
 \mathcal X(b\rho)\le\min\{J_{0,R}^{\rm FJA},\Lambda b_R(L)\},\qquad
 \mathcal X(b\mathbf1_{\{\rho\ge u\}})
 \le\min\{J_{0,R}^{\rm FJA},\Lambda b_R(L)/u\}.
 \quad}
\]
这里 \(X=C,K,E\) **分别**成立，\(0<u\le1\)，\(b\) 是原历史可预测的 \([0,1]\) 掩码，
\[
 b_R(L)=\min\{1,16(2L+3)^3\delta_R\},\qquad
 J_{0,R}^{\rm FJA}\le3.
\]
它不是三个费用之和共享一个常数的断言。直接连接费用这一行不使用 ordinary 比较。

## 4. 重叠路径与不限制单条深度的可支付区域

对由粗数据选出的有限补边见证族 \(\mathcal B=(B_1,\ldots,B_m)\)，定义
\[
 K_{ij}=p^{-|B_i\cap B_j|},\qquad
 \operatorname{Cap}_p(\mathcal B)
 =\left[\min_{\theta_i\ge0,\ \sum_i\theta_i=1}
              \theta^\mathsf TK\theta\right]^{-1}.
\]
归一化 Bernoulli 成功指标的 Gram 表示与 Cauchy–Schwarz 给出
\[
 \rho_\lambda\ge
 \Pr_p(\text{至少一个见证成功})
 \ge\operatorname{Cap}_p(\mathcal B).
\]
因此上述原费用预算也适用于这个 score、其阈值及可数有限族上确界。它是缺失边见证的能量容量，未与原生 Green 容量或 CCL 的受保护核心容量等同。

若缺失边集合两两不交，则
\[
 \rho_\lambda\ge1-\exp\!\left(-\sum_i p^{|B_i|}\right).
\]
所以存在这样一族且 \(\sum_i p^{|B_i|}\ge s>0\) 的区域，费用至多
\[
 \frac{\Lambda b_R(L)}{1-e^{-s}}.
\]
这里不限制单条见证的深度；已知正路径部分可以重叠。不过，长见证所需的数量可能随长度指数增长，实际深余项具备这种几何的概率或费用质量尚未证明。

大量见证共享瓶颈时不能按独立成功计数。若某个缺失边集合 \(C\) 包含于所选族每一个见证，**该族**的成功概率及上述容量至多 \(p^{|C|}\)；只有 \(C\) 包含于所有可行见证时，才能用它约束完整 \(\rho\)。正文的有限 Bernoulli 校准不被称作实际临界立方格上的正费用例子。

## 5. 怎样替换既有深度余项

沿用 AEV 的首次低响应入口前窗口与三个 split 事件，定义
\[
 \mathsf R^\rho(u)=
 \mathsf M\cap\{\rho<u\}
 \cap\mathsf T_2^c\cap\mathsf T_{\rm gen}^c\cap\mathsf T_\Sigma^c.
\]
重用 AEV 的各组成证明，把原深度预算替换成 \(\Lambda b_R/u\)，所得总误差为
\[
 \mathfrak B_R^\rho(u)=
 (J+u^{-1})\Lambda b_R(L)
 +(2p^{-1}+t^{-2})\Lambda h_Lq_*
 +2160/B_{\rm clk}^2+c_R\eta_0+\ell_R.
\]
\(\mathcal C\) 和 \(\mathcal E\) 各自与其新余项的差至多此量；\(\mathcal K\) 另有一次 \(t^{-2}\ell_R\)。\(q_*\le8\delta_R\)、\(c_R=3-2\delta_R\)、\(0\le\ell_R\le\delta_R\) 及 \(h_L\) 的定义保留 AEV 原合同。

取 \(u=p^M\)，有
\[
 \mathsf R^\rho(p^M)\subseteq\mathsf R_M,
\]
而总误差与此前深度 \(M\) 的预算相同。这是余项的集合包含；没有宣称实际物理律下包含严格，也没有重复相加旧完整预算。

在一个已给定的正亏损塌缩族上，若 \(\Lambda=\delta_R^{-\theta}\)、\(0<\theta<1\)、\(L=O(\log(1/\delta_R))\)，可取 \(u_R=\delta_R^\gamma\)，\(0<\gamma<1-\theta\)。支付条件 \(\Lambda b_R/u_R\to0\) 成立；**低可靠性余项随尺度消失仍未证**。

## 6. 固定尺度穷尽为何没有解决原题

在实际 supported heavy 分支，所有 post 第一残余源都沿已查询奇边连到原根。原辅助命中事件又要求同一剩余第一流从该源到目标球的一条有限路径。故正费用支持必有有限可补见证，并有
\[
 \rho>0\quad\text{各费用测度下几乎处处},\qquad
 \lim_{u\downarrow0}\mathcal X(\rho<u)=0
 \quad(R\text{ 固定}).
\]
这只用 P58 的 root access 和 hit support；没有调用其更强双路径穷尽或新的多电流组件有限性。

固定 \(R\) 可以把阈值取得很小，不意味着能沿尺度选择同一个 \(u_R\)，同时使低尾费用与 \(\Lambda b_R/u_R\) 消失。仍需要实际粗几何的统一低尾估计，或保留原法则与所有源因子的另一项原费用预算。CCL 的容量乘原历史占用、完整未加权逆源费用，以及连接到目标幂归一化的尺度族输入仍未由 MWA 支付。

源费用、Gaussian 查询位置及实际 attachment 密度范数的后续结果另作研究批次处理，未以本批 MWA 审查票自动采用。

## 7. 阅读、形成与发布边界

数学作者为 /root/explore_activation。root 提出研究任务、提供已发布来源定位，并在冻结前提醒“所选族瓶颈”与“全部见证瓶颈”的区别及 root-access 的来源边界；这属于形成阶段贡献，root 不担当本稿独审。/root/frontier_review 未参与 MWA 的新证明形成，冻结后逐段审查 364-LF 主文与 258-LF 作者账，并全文读取 AEV、CK、P58 三对直接原稿／完整审稿共 1697 LF。

[完整新审稿](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-physical-multi-witness-reliability-budget.md)为 26645 B / 234 LF；[审查来源账](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/physical-multi-witness-reliability-budget-review-sources.json)为 24350 B / 491 LF；[最终身份回执](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/physical-multi-witness-reliability-budget-review-identities.json)为 4363 B / 119 LF。最终审查冻结于 **04:26:41 UTC**，一份连续 MWA 新非作者票、零祖先新票。root 完整读取三件并逐一重算五项身份。审者对七件源复制中一个额外末尾 LF 的恢复过程完整保留，没有修改远端来源。

作者在其另一个 AGO 独审阶段结束后，于 **04:36:38 UTC** 才打开本 MWA 审稿，全文读完 234＋491＋119 LF，接受范围内结论而不更改冻结作者对。[作者接收记录](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/physical-multi-witness-reliability-budget-author-acceptance.md)于 **04:37:49 UTC** 固定，4172 B / 22 LF；root 也完整读回该接收。原主文与作者账中“未独审／publication null”的声明保留其冻结时态，由本采用层记录后来实际获得的审查。

root 本轮还完整读取当前 AEV 主文、CCL 主文及全审、LC-v2 主文及全审、OQ 主文及全审，按原稿分别保留其实际测度、停时及来源合同。完整读取 MWA 与作者账、frontier 备忘录及来源账；对 plain handoff 的 P58 与后续 P59/P60 节、peer333 两份新报告按上述精确范围作报告层接入。不同人的阅读与审查不互相代计。

首次 plain P58 carrier 的 canonical fetch_file 返回正确 blob 标记但正文为空；经同一不可变 blob 的完整读取恢复，并核对 carrier 与两处 raw_text 的五项身份。一次恢复脚本的语法错误发生在执行前，无副作用；使用修正后的自写元数据代码完成恢复。若合并显示截断，则单独补读受影响范围，不将空响应或截断计成完整阅读。root 一次本地 identity 命令误把第二文件名传为输出路径，覆盖了 peer333 新 ENTRY 的 scratch 缓存；原远端和完整 canonical 响应未变，随即从该原响应恢复整份 UTF-8，并重新核同全部身份。此前 changed-lines 阅读来自完整原响应，不来自误覆盖缓存。具体故障与恢复进入来源账。

本轮程序仅作自写文本、JSON、字节与树 metadata 操作，Python 经 uv；没有数学程序、枚举、模拟、形式检查器、收到的 helper 执行或 Git CLI。仅在本 unit 新增本批原件并更新当前 ENTRY；其他 unit 和已有数学原件保持只读。发表前后完整树与逐文件原文回读的实际结果由独立发布回执记录，本文不预记未发生的 ref 更新成功。
