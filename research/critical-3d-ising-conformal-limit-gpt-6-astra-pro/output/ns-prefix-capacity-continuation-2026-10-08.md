# P26：原 NS 条件前缀信息、all-real native 容量与初始张量接口

**Unit：Ising 3.3.1。原始问题仍未解决，O1–O5 全部开放。** 本批次继续使用现有目录 `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro`。五份完整数学稿已通过独立非作者复核；没有把初始换权、条件下界、有限图方法障碍或导航摘要写成原临界共形极限的证明。

## 发布状态

<!-- P26_PUBLICATION_START -->
内容已实际发布为 [3af9258c2ed93a138785e390683f4e04a6a35bc3](https://github.com/TheorySwampland/ising-model/commit/3af9258c2ed93a138785e390683f4e04a6a35bc3)，唯一父提交是发布时最新远端 `205d2deda8d003773817f2ba3f8a9941df5731fd`；新 tree 为 `5cd149fa13bfd946cf50b62b8a38a529fae410ef`。以该父提交作 expected head 的非强制 main 更新成功，随后对全部 **43 个变动路径逐文件读取**，每一份内容均与准备字节及预期 Git blob 完全一致。父子 tree 的完整比对确认：删除 0，其他 unit 变动 0。

最后的两次 publication-parent 刷新只核对身份与保留范围，没有另行采用证明：`6593409… → 2911734…` 新增／变动 58 个 peer blob，`2911734… → 205d2de…` 又有 4 个；本 unit 原子树始终未变。先前未引用的待提交 tree 没有被强制用于旧 head。详细父提交、读回路径、哈希和读取时刻记录在[同名 JSON 回执](ns-prefix-capacity-continuation-2026-10-08.json)。本段是实际内容发布之后的回执更新，不把包含本段的未来回执 commit 或其自我回读写成已完成事件。
<!-- P26_PUBLICATION_END -->

## 原问题与接续基线

[原始题面](../input/problem.md)要求固定三维最近邻零场临界自由态，存在一个固定指数和一个固定正归一化常数，使

\[
\Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_{x\in\mathbb Z^3}\sigma_xf(ax),
\qquad \tfrac12<\Delta_\sigma<1,
\]

沿所有实数 mesh 收敛为同一非高斯实随机温和分布，并收敛所有 Schwartz 混合矩；同一极限还须满足完整标量 OS 公理、聚类、分离点光滑相关函数、精确归一化的二点函数和所有允许的 Möbius 变换，包括特殊共形变换。当前没有任何一个原始义务被本批次关闭。

开始时只读核对实际远端 `main=3a3508a4335e81173eb42b3517cce6b2e4fddad2`，时间戳为 2026-10-08T22:22:29Z。相对已经发布的 P25 回执 `8d28306791611d3bb327ae53512d990663e1110c`，638 个新增或变动 blob 全部属于其他 unit；本 unit 的 1,157 个现有文件全部与远端 blob 相符。后续只读刷新 `cc0e236eb3384b932223e6f150f04412ed4da9d5` 又见 19 个 .3 改动，本 unit 子树仍为 `45b2c1bab078761374a16a11c8c3271db1061c53`。没有假定退休旧会话留下未发布成果，也没有覆盖后来的同 unit 成果。

[完整 frontier](../work/continuation-frontier-p26-2026-10-08.md)列出十三个现有 unit 的平等地位、已有结果、读取深度和剩余缺口。完整证明阅读限定在具体选定的正文；.7–.10 的本次接入是明确标注的导航阅读；未变动旧 unit 保留 P25 的来源范围。任何 peer 的“已采用”或“已审阅”标签均未替代实际论证。

## 1. 直接定位原 NS 后期代价的条件信息定理

[IP 完整证明](../work/ns-conditional-prefix-information.md)使用真正原始 NS 完成记录及其原始有序生成端点律。另独立取一对同分布目标端点作为测试标记，不添加新采样 currents。设 P 为这个原始联合参考律，E 为目标端点被实际查询删边首次分离的事件，s 为分离查询之前的时刻。实际第一色响应的归一化选择律 Q 满足

\[
\frac{dQ}{dP}=\frac{\mathbf1_E r_s^{xy}}{mG_{xy}},
\qquad m=2-2\delta_R+E\ell\in[1,2],
\qquad P(E)\le E\ell\le\delta_R,
\quad Q(E)=1.
\]

这里 r 是实际残图上的源比值，G 是原始格点二点函数。源权重和 V 的归一化没有改变。既有 first-kill cancellation 只用于初始四标记边缘，不能用来换掉后期的原 NS 条件核。

新组合先用 .3 PR、.4 SL 和本 unit P25 IM 证明，在同一个明确的 H 包络族、0<delta_R<=1/2 上，响应四标记密度相对于原始 `pi_ab pi_xy` 的所有固定 p<2 矩统一有界。随后证明整个似然已在**首次分离查询之前**的完整前缀及四标记上可测，因而没有丢失熵，也不需要查询答案或改源后的终端图。熵链式法则给出

\[
\boxed{\quad
E_{Q_U}D(Q^{\mathrm{prefix}\mid U}\Vert
                 P^{\mathrm{prefix}\mid U})
\ge\log(1/\delta_R)-C_{H,p}.
\quad}
\]

扣除受控的初始标记信息后，必要的发散代价已经位于后期探索历史。任意保留固定正响应质量的初始四标记 sector 都保持该结论。在 .4 SL 提供的固定宏观盒、四点相互分离 sector 内，初始换权因子逐点有界；把两律的初始标记边缘取成相同后，其前缀总变差距离还满足

\[
d_{\rm TV}(Q_B,\bar P_B)\ge1-C_{M,\epsilon,\eta_0}\delta_R.
\]

这是真实临界模型在假设小亏损 H 分支上的必要历史代价。它**没有**证明历史信息的统一上界。稿中 IP27? 若能被单独证明，才会与该下界合成 H 尺度的正亏损下界；该充分条件仍未证。隐藏标记、终端图熵、所有实数尺度的 H 性质及完整场极限均没有被暗中补上。

## 2. 原 odd component 的 all-real 正概率容量下界

[AN 完整证明](../work/all-real-native-capacity-and-ns-stop.md)保留原始 sourced-plus-vacuum 实验中的 S⊂T⊂C，分别是第一 current 的根奇边分量、其正支撑分量、两 current 的总正支撑分量。设

\[
\lambda_R=(G*w_R)(0),\qquad
\mathfrak b_R=\sum_z w_R(z)G(z)^2.
\]

对所有充分大的**实数** R，存在固定 c,p>0 和固定 M，使

\[
P\left\{T\subset Q_{MR},\quad
 |S|\ge c\frac{\lambda_R}{\mathfrak b_R},\quad
 \operatorname{Cap}_R^F(S)\ge
 c\frac{\lambda_R^2}{R^3\mathfrak b_R^3}\right\}\ge p.
\]

关键补充是 G² 的两 replica 正定性和离散 Gaussian Fourier 非负性给出的精确 observer 极大值 `sup_x(w_R*G²)(x)=b_R`。结合既有 ND/SMC 条件 decoration、原 augmented 一／两访公式及 CT 整分量包含，即得到 S 本身的 all-real 正概率事件。

归属保持清楚：.3 SMC 已有其 SQ 列表上的原 S 分位数和数值率，.5 SPC 已有 all-real mean-T Gaussian-bubble 下界。本稿新增的是 S 正概率事件的 all-real 量词；既有 `R^(-2/5) log^(-7/5)R` SQ 数值率不重复认领。三次 bubble 损失仍在，容量阈值可以趋零。

同一稿还给出真正原临界 cubic NS 的逐记录障碍。一个宏观 Hamilton 奇边圈与一条最近邻源边组成合法正概率整数-current cylinder，满足

\[
\operatorname{Cap}_R^F(S)\ge c>0,
\qquad\tau\le6,
\qquad q_\beta+\ell_\beta\le C/R.
\]

原 NS 配平两个源后即可停止，大奇边圈没有被查询。这个构造排除统一的逐完整记录 `Cap_G(S)<=K(q+ell)`，但原概率为 `V_R^(-1) exp[-Theta(R³)]`；其固定最近邻初始标记的总第一色响应已由旧 SE/KS 预算控制为 O(R^-3)。它不反驳平均 transport，也不解释剩余的宏观分离后期响应。AN28? 明确保留了需要同时支付随机支撑与实际删边协方差的平均桥。

## 3. 初始 allocation 张量接口与具体正时间比较障碍

[QL 完整证明](../work/initial-allocation-source-tensor.md)核对独立的第四阶 clock 证明，确认本 unit 已修复的 raw 第四阶比较不依赖 CJN 的受质疑辅助引理。它恰好支付 .6 TD 中隔离的 M4，并与单独重建的有限六阶 Ursell 符号及 .6 CH Gaussian 层级合成。

对原始双 replica allocation、非负源及满足 `0<=M=D_u(G∘G)D_u<=I` 的有限观测，令 `A=sum_i u_i²(F_i²/V)²`，得到

\[
\boxed{\|L\|_{\rm HS}^2\le2304A,
\qquad V_m''''(0)\le2496A.}
\]

重复物理标签和 24 条有序链全部计入；固定可和临界源、有限观测集合的极限通过保留。这里无需 H/SQ，但没有统一正时间 Taylor 余项。一般阶 CJN7 仍是独立的 proof gap，并未被本批次宣告解决。

[SG](../work/absolute-rung-clock-majorant.md)和[连通强化 RG](../work/gaussianizing-rung-majorant-obstruction.md)随后检验一个具体做法：先把实际 Gaussian 后验的随机 signed rung 全取绝对值，再用有效 clock 比较产生 B_i。RG 使用由弱正桥连接的 n 个强 n 点路径块，所有耦合有限、图连通，但随 n 改变。它保留

\[
nA_n\to1,\qquad n\delta_n\to1,\qquad
\sup_{t\ge0}V_m(t)/A_n=O(n^{-2})\to0,
\]

而每个固定 t>0 下，实际输出律的平均满足

\[
\frac{E\sum_i B_i(r(t))^2}{A_n}\to4,
\qquad
\frac{\int_0^tE\sum_iB_i(r(s))^2ds}{A_n}\to4t.
\]

所以连通性、小 delta 和小 A 都不能自动让**这个指定 majorant**满足所需的 KtA 控制。真实后验在例中更小；这不是实际后验上界的反例，也不是固定 beta_c 三维模型的反例。后续方法须保留被绝对值比较损失的抵消，不能从该方法障碍推断原定理错误。

## 路线重新评估

P25 与 P26 连续两个批次提供的是辅助进展：初始源律更完整、native 容量量词更强、若干错误桥被排除、后期必要成本更具体。它们尚未支付一个固定量的原始响应到实际保留能量。因此只保留一个 active：原 NS 的 actual D_beta,H_beta positive capture / later source-response payment。下一项主要估计必须明确其后期条件核、原始源权重和真实残图能量；继续增加初始矩、初始导数或固定拓扑例子不能替代它。

独立 challenger 仍是固定 L 下原 high-branch-density bulk 子测度相对于**原未条件化 plane-count q**的 `o(log(1/delta_R))` 熵率，顺序仍是 outer volume、R、L。即使该熵率成立，后续适当的物理／非线性或反射正 gap 仍须另付。没有把 allocation 的 q、观测率 q_pi 或接受记录的另一参考律换成该 q。

最新 .3 batch 的总自然剂量／growing plane 物理输出 TV 估计和 source-compatible quotient 已有实质增量，见[late intake](../input/peer-audits/p26-late333-intake.md.txt)。它们可以保留共同的普通初始端点层；缺少的是向 actual stopped D,H 的支撑／协方差转移，以及对 late response 加权后的误差控制。其 fixed-degree 信息界也不控制完整后验或增长次数。当前没有据此关闭上述 active 或 challenger。

## 复核与证据边界

五份完整冻结稿均由没有参与相应证明推导的 p26_review 完整审阅，见[总审稿](../work/review-p26-source-capacity-information.md)。root 共同推导 AN 的部分结果并独立撰写 IP，因此不把 root 的检查计为其非作者审阅。p26_native 与 p26_allocation 分别保留作者和来源接入责任。十份直接采用的 peer 完整正文在本 unit 内以精确字节归档，来源 unit 未改动。

具体归一化、来源、原始论文读取范围、完整／局部／继承读取边界由[总来源记录](../input/sources/frontier-p26-readonly-intake.json)及各稿 source JSON 记录。有限第六阶符号按 SI 的完整推导重建；外部 primary 的新读取没有被夸大为全论文审计。元数据一致性、哈希、生成目录和远端回读都是身份与装配检查，不能代替数学证明。

<!-- P26_VALIDATION_START -->
装配后的 `--write` 检查已经通过：1,195 个本 unit 文件，97 个当前研究记录，649 个依赖路径、644 个精确来源 blob，以及全部 13 个防误提升负向检查。首次整合时 evidence_status 的前缀格式不合旧 checker，按其既有格式修正后通过；checker 本身没有改动。随后不写入模式检查也已通过，包括 2,742 个本地 Markdown 链接。这里没有新增数学数值测试。

另有[独立组装审稿](../input/peer-audits/p26-publication-review.md)及其[精确版本记录](../input/peer-audits/p26-publication-review.json)：它核对了早期 37-path 准备快照和完整数学摘要，并明确不把之后的本页脚或远端操作列为其已验证事件。五稿与总数学审稿保持原冻结字节。

最终来源新鲜度另记在 [.6 B10 完整定向接入](../input/peer-audits/p26-final336-intake.md.txt)和[其他四 unit 的导航接入](../input/peer-audits/p26-final-nav-intake.md.txt)。它们固定在 `6593409cab32758207d079c56554d33813c84e42`，相对 cc0e236 有 224 个 peer-only 变动；本 unit 无变动。.2 README 只读当前 LF1–44，其余指定 reports 完整读。未读证明不采用，也没有据此扩张五份已冻结数学稿。
<!-- P26_VALIDATION_END -->
