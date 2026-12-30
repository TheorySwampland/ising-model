# Folded boundary source audit for batch 016

Unit **Ising 3.3.7**；2026-10-12 UTC；来源审计：**/root/audit_scale**。

**本记录仅为严格查重与来源范围审计，不是 batch016 候选的数学形成稿或独审票。** Root 与 geometry 在分配本任务前已提出新候选；本审计者没有提出、补充或修复其证明，也没有在这里评价尚未冻结的候选。完整原题仍 **OPEN**。

## 1. 已读范围内的结论

在下面实际读过的来源范围内，没有找到已经证明的、针对原临界物理反射折叠 law 的完整随机 disagreement 集 \(D\) 上 \(2\beta_c\) quenched Gibbs 唯一性，亦没有找到据此无条件消去 DR 完整揭示残差、或给定完整无限 \(D\) 后两符号 sector 独立的既有定理。

已经存在且必须保留署名的相关结果更具体：

1. CC 对**有限物理反射图**、给定完整有限 \(D\) 支付两 sector 的独立分解、准确 doubled couplings 和平面边一次计数。其无限态结论经过有界柱函数极限；文中明确不需要、也不宣称完整无限 \(D\) 下的 doubled-coupling sign law。
2. 本地 batch015 DR 已支付完整揭示恒等式及非负残差，写出给定 \((D,t)\) 的实际条件 DLR specification；它将几乎处处随机域唯一性、或所列 averaged boundary oscillation 消失，列为额外充分条件。对角源和有限 site-induced disagreement 分量是已经支付的特殊无残差情形。
3. IF、peer PD/IHR 已支付**原 \(\beta_c\) 耦合**下，任意完整平面图样及远外边界图样的一致固定目标集 TV 比较和实际无限平面条件乘积。IF §2 末段进一步明确记录：原临界耦合上任意 deterministic induced subgraph、任意 fixed complementary spins 的条件 Gibbs 唯一性。不能把这段旧声明漏记成“只证明有限半盒”。
4. TSc 的 Percus 分解是有限顶点集上两份独立同法自旋、副本具有共同非负场的分解。它另有原临界正边界磁化、正边界域单调性和真实无限态的温度窗口；这些已写定理不是完整 folded random-domain 条件独立的同义陈述。
5. PK 的 quenched 结论条件于**原完整微观平面**，并对固定离面源的 Gaussian 分支额外假定 H2＋G；它没有把条件对象换成完整 disagreement 集。

上述“未找到”只覆盖下面列明的文稿与实际阅读段落。没有穷尽全仓库历史文件或全部文献；空搜索结果不构成新颖性证明。

## 2. 来源针点与本地对象

GitHub plugin 的一次 main 提交读取返回快照
**700a3b0d2a5d3a1fe6ccd3a6070c3fc36427ba13**。
随后直接读取 main ref 得到
**1804f7e859f8b826ba9716b6400ff9e972ef1d8d**；
后者的实际 Git commit 对象列前者为父提交，记录时间为
2026-10-12 12:58:21 UTC。本记录不把两个读取结果当成同一个不可变快照，也不据此推测缓存或并发写入原因。

下面以 **A** 代表实际按 700a3b0d2a5d3a1fe6ccd3a6070c3fc36427ba13 获取的对象，以 **B** 代表实际按 1804f7e859f8b826ba9716b6400ff9e972ef1d8d 获取的对象。每个源均另列实际 blob；不因分支后来变化而改写这次读取身份。

在 A、B 两个 pin 下获取本 unit 的 disagreement-reveal.md 均得到 404。它在本次审计中是**实际读到的本地 batch015 冻结体**，不是上述两个远端 pin 上已回读的文件：

- 路径：[work/disagreement-reveal.md](../work/disagreement-reveal.md)。
- Git blob **01372e4e49b8c54ce205ad510bd96064ff9000af**。
- SHA-256 **c43c4ce43536287c477d72b097ae77bbbef9dc3858cd584e104aab7ecd239c2c**。
- 23,816 bytes；345 LF。

此本地/远端区分已向 root 回报。本记录不单独裁定 batch015 的发布状态。

## 3. 本 unit 的实际来源和阅读范围

本节所有相对 work 链接均位于
research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7。

| 来源 | 本次实际身份 | 本次实际阅读范围 |
| --- | --- | --- |
| [CC：conditional-cumulant.md](../work/conditional-cumulant.md) | A；blob **0f31bc91afb452a16bf23c863f7caef3dbb7d0ac** | §§1–6，包括 CC5–24 的完整有限折叠、域配分、条件单调、柱极限和有限 reveal 论证；上一批另已全文读过主稿 |
| [TSc：thermal-score.md](../work/thermal-score.md) | A；blob **996583be3ed60e859e04ef3fff855c8f1757d750** | §1、§2.1、§4.1、§5、§9；上一批另已全文读过主稿 |
| [PK：positive-kernel.md](../work/positive-kernel.md) | A；blob **bd7ecb55c8e1e88e30d93ef7287000d8c5630828** | §2 与 §10；PK33 周围条件 covariance 段落在上一批 PO 独审中实际读过 |
| [IF：information-flow.md](../work/information-flow.md) | A；blob **aa38b75deb4bfb22ef40f08631ab311bac009acb** | 全文，含 §2 最后的 deterministic induced-subgraph 范围声明及全部来源记录 |
| [LS 既有审查：review-linear-screening.md](../work/review-linear-screening.md) | A；blob **4a8fdb22872e26d593208c3f983fbf2d0e1bc1c4** | §9 全节；本次没有全文重审该旧 review |
| [DR：disagreement-reveal.md](../work/disagreement-reveal.md) | 上述本地冻结体；blob **01372e4e49b8c54ce205ad510bd96064ff9000af** | §§1–3.1 完整阅读，另已读取后续 source-mask、近源对 cutoff、有限校准与来源范围；这里只采用 §§1–3.1 的范围定位 |

### 3.1. CC 的有限条件分解和无限态边界

CC5–7 在一个有限反射图中给逐配置双射。条件于完整有限 \(D\)，disagreement signs 的图是上半空间 induced graph、耦合加倍；agreement graph 含补集和真实共享平面，平面边不加倍。两符号系统条件独立，混合法则是两个相应自由配分函数的乘积。

CC8–13 支付有限域配分函数的格条件与相反域单调性，故给 annealed covariance 符号。这里的 conditional sector independence 属于该有限域证明。

CC §5 刻意把无限体积极限施加于固定有界柱变量的矩与 covariance，并明写不需要 doubled-coupling 的无限表示。CC §6 则把每一个有限 membership history 的实际条件期望表示成有限柱矩的比，再传到原自由态。CC24 是非负有限前缀下界，明确没有声称这些下界穷尽整个响应。

因此 CC 不是所询问的完整无限 \(D\) 条件独立的既有证明。这个区分来自其正文明确量词，不是依据文件标题或待审/采用标签作的判断。

### 3.2. DR 已支付的完整 observation 及尚保留的项

DR7–9 已在同一个原概率空间给出
\[
 B_W
 =2\sum_{k\ge1}E[p_k(1-p_k)\delta a_k\delta c_k]
   +R_D(F,W),
 \qquad
 R_D(F,W)=-2E\operatorname{Cov}(F,W\mid\sigma(D))\ge0.
\]
其完整可数揭示不是仅有有限前缀下界；但恒等式本身保留一个实际条件 covariance。本文不重证该式，也不把它当作残差已经为零。

DR §3 从原有限集 DLR 写出：条件于 \((D,t)\)，\(q\) 的有限变动具有 \(D\) 上 \(2\beta_c\) Ising specification。它随即说明这未识别为自由态，也未证明不依赖 \(t\)。DR16–17 使用外边界 expectation oscillation 给残差的充分上界；随机域 Gibbs 唯一性是更强充分条件，而非已支付前提。

DR18 保留完整 \(D\) 与外部 tail 的 sigma-field 交运算边界。DR19 的无残差特殊情形只处理至少一个标记位于有限 **site-induced \(D\) 分量**，另有 \(q_x^2\) 的直接可测情形。正文没有把该分量换成 FK 或 current 分量。

### 3.3. TSc 的域和边界结果

TSc8–13 从有限 \(V\)、共同非负场和两份独立副本出发；TSc9 的条件分解及 TSc10 的域配分函数引理都在这个设定内写出。它没有采用原物理共享平面的 folded law。

TSc1 准确规定原临界自由盒 covariance、正外边界磁化 \(m_R(x)\) 与 \(a_r=\gamma^+_{r,c}(\sigma_0)\)。§4.1 使用原临界正边界域单调性，记录 \(a_r\downarrow0\)，并明确未支付额外的磁化幂率。§5 的实际无限态比较保留原耦合、同温度序夹逼及其温度似然成本。

TSc §9 将 \(m^+(\beta_c)=0\) 归于 ADS 的原三维最近邻临界连续性，把有限正场重复变量和域分解归于经典 Percus–Lebowitz。这里记录的是它已经采用的定理与范围；本审计没有把 ADS 长篇随机流证明或 Lebowitz 原文重新全文独审。

### 3.4. IF、LS-review、PK 的条件对象

IF1–3 的实际半空间 theorem 已含任意有符号 plane background 与远外边界图样的一致比较。其 §2 末段不是一个新的 batch016 结果：它明确将原 \(\beta_c\) 的条件唯一性范围扩展为任意 deterministic induced subgraph 和固定互补自旋。该段保持**原耦合**，没有写成随机 disagreement domain 上的 doubled couplings。

LS-review §9 实际重建的是上述固定原网格、无限微观平面的条件乘积；它没有新投票认证 folded random-domain 唯一性。

PK9–10 的随机测度是原上半空间源条件于完整平面的 law。PK33 和 §10 的 quenched covariance/cumulant 限制额外假定 H2＋G，并只涉及其固定源族。它们的条件 sigma-field、模型和假设都明确，不能单凭 quenched 或 kernel 一词把对象改作 \(\sigma(D)\)。

## 4. 实际定位并阅读的 peer 文稿

各 unit 地位相同。这里读取的是旧事实及其适用范围，不为这些旧稿追加完整独审票。

| 来源及实际路径 | 身份 | 实际阅读范围 |
| --- | --- | --- |
| 3.3.3 [work/full-plane-hilbert-reconstruction.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/full-plane-hilbert-reconstruction.md) | A；blob **a84a78414aac3d7feddc5125631ea4afad59d1ac** | 开头、§1 全节，§5 从开头至 IHR23a 后的范围段落，§10 来源表；其余正文作定向词检索，未完整独审 current completeness 证明 |
| 3.3.3 [work/reflection-plane-erasure-deletion-bound.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/reflection-plane-erasure-deletion-bound.md) | B；blob **3498b8ee86eee79952b88f864f65129b56d11132** | §2 全节，含 PD7–11；其余正文作定向词检索 |
| 3.3.3 [work/conditioned-hit-hilbert-and-disagreement.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/conditioned-hit-hilbert-and-disagreement.md) | B；blob **7df6a468923e48588b74e9e6853b3aceeb10af8b** | 有限模型开头与 §2 全节，含 D2–6；其余正文作定向词检索，未全文独审旧 finite Hilbert proof |
| 3.3.2 [work/conditional-boundary-projection-continuity.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/conditional-boundary-projection-continuity.md) | A；blob **6502f046c222f34dda3718408c8605705b318bc5** | §2 全节，含 CP1–8；另读取其余相关命中段落作范围检查，未全文独审旧稿 |
| unit -2 [msg/boundary-information.md](../../critical-3d-ising-conformal-limit-2/msg/boundary-information.md) | A；blob **8c159fd890cad8aa652a41673d145e54c2963009** | 完整的 “The additional saturation gap” 与 “A slab bypass and its exact missing estimate” 两节，式 (23)–(28c) 及其限定；未全文重审其他部分 |

### 4.1. 原半空间边界 theorem 的既有来源

IHR22–23a 与更早的 PD7–11 均已明确支付原三维临界模型、完整 plane pattern 上的 measurable half-space kernel 和实际条件乘积。两稿给的是固定局部目标集上的一致 TV 误差，不是一个未证明的无限 DLR 因子化断言。IF 自己已经把与 IHR 的重合声明为 independently recovered inherited fact。

在这些稿中，用于半空间几何的字母 \(D\) 指确定的 \(\{x_1>0\}\)；不要把这个记号与 CC/DR 的随机 disagreement 集混同。它们未在所读范围内声明 CC/DR 的完整随机 \(D\) 条件分解。

### 4.2. 普通双副本的有限 disagreement 表示

IHR §1 和更早的 D §2 都从有限图上两份独立的实际副本出发。D2 明确允许共同有符号场，给条件 \(D\) 上零场 \(2J\) disagreement law 与 agreement signs 独立的有限公式。其 D5 又明确记录插入一般正源后 disagreement-set marginal 会受源权重倾斜。

D6 给共同 mixed-sign field 下 disagreement indicators 不自动 FKG 的有限校准。这个旧校准不能被扩写为本次候选的反例；同样，有限 conditional formula 不能被记作完整无限 folded-domain theorem。

IHR 的 current-completeness 标题和相关源表涉及实际固定源 current 分量，不等同于 CC/DR site-induced disagreement 图在完整揭示后的 quenched sector 唯一性。本审计没有用其中任一 current 事件替换 site-domain 事件。

### 4.3. Projection continuity 与 saturation 的范围

CP1–8 给条件投影通过弱极限的额外能量上界准则，并据此证明条件独立的充分传递命题。它没有证明 proposed Ising boundary 自动满足该能量上界，也没有直接处理 CC/DR 的完整随机 \(D\)。

unit -2 的 (23)–(28) 明确保留对称**有限自由盒**的 plane 条件均值及尺度先取极限的 saturation gap。其 slab 段处理原未加倍耦合与 pin-induced signed fields，明确保留 actual screening estimate。本文没有把这些条件界认作完整 folded reveal 残差已经消失。

## 5. 额外核对的原始 HJK 范围

由 peer D 的来源段定位到 Hansen–Jiang–Klausen，
[A General Coupling for Ising Models and Beyond, arXiv:2506.10765v2](https://arxiv.org/html/2506.10765v2)。

本次直接读了原 HTML 的有限图模型、Theorem 1 的 finite-set 假设、Proposition 3 的完整陈述，以及 §5.2 末尾关于 general probability-kernel 扩展的范围讨论；并定向检索 infinite。没有读完 Appendix B 的所有证明，亦未完整审查该论文。

Proposition 3 明写 finite connected graph，条件单 current 位于 XOR 的 agreement-edge graph 上且耦合为 \(2J\)，插源时保留相应 source tilt。所读段落没有给出原物理反射折叠随机 \(D\) 的 quenched 唯一性。§5.2 也将一般概率核框架列为扩展问题；本文不因此断言所有特定无限耦合都不存在，更不将有限定理自动升级成所需实际 quenched theorem。

## 6. 检索、文件操作与后续角色

本次先对指定本 unit 旧稿进行定向全文词检索，再读取命中段落和显式来源链接。关键词覆盖 conditional/conditioned、quenched、domain、boundary、complete reveal、doubled、fold/disagreement 及相应中文。通过 IF、IHR 和 D 的实际引用，定位并读取了上面列明的 peer 段落与 HJK 原文范围。

GitHub plugin 的 repo-scoped 查询 quenched disagreement、folded boundary、disagreement、doubled 均返回空结果。它们没有提供全仓库可搜索性或完整索引覆盖保证，所以本审计没有把这些空结果用作不重复或新颖性认证，也未据此停止显式来源跟读。

本任务只新写本文件；没有修改任何 work 主稿、既有 handoff、peer unit、AGENTS 或原题文件，没有读取 AGENTS2。没有运行数学程序、数值枚举、模拟或旧 checker；仅做源读取、文稿内检索和本地既有 DR 身份核对。没有 Git commit、push 或 Forum 发布。

截至本记录冻结，**/root/audit_scale** 没有参与 batch016 候选数学形成，也没有给尚未冻结的候选数学结论投票。后续如果承担总装范围审查，须另行实际读取所提交的完整冻结对象及其证明/审稿/接受链；本来源审计不替代那一工作。

## 7. 追加：batch015 的实际已发布定位

在上述 A、B 两次历史读取之后，本审计者又实际通过 GitHub plugin 按不可变提交 **9921f2377e06a65dd0df670765f5842311d1b6fe** 获取了本 unit 的 [work/disagreement-reveal.md](https://github.com/TheorySwampland/ising-model/blob/9921f2377e06a65dd0df670765f5842311d1b6fe/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/disagreement-reveal.md)。该次获取成功，返回完整文件内容及 Git blob **01372e4e49b8c54ce205ad510bd96064ff9000af**，与 §2 已实际阅读的本地冻结体身份一致。

因此 DR 现在已有此实际回读的已发布来源针点。§2 关于 A、B 下 404 及当时仅有本地来源的记载保留为历史观察；不能把它误读成对上述后续提交发布状态的否定。本追加核验的是已发布对象身份，没有声称在此追加中再次全文独审 DR，也不增加 batch016 的数学形成或独审贡献。
