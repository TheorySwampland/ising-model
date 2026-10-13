# Batch 041 — 串并联网络上的 current 非线性逆模量

Unit：**Ising 3.3.7**。原始三维临界 Ising 非高斯共形标度极限问题：**OPEN**。

本批次在一个严格限定的有限图类别上，建立“增强交会概率不能保持正下界而实际两流连通概率趋零”的统一定量定理。它为寻找原三维模型的非高斯四点下界提供一个已付归一化的比较原型；没有把这一原型当作原模型上的比较定理。

## 1. 完整对象与结论

完整证明为 [series-parallel-current-reverse-modulus.md](../work/series-parallel-current-reverse-modulus.md)，十节、SPR1–31及全部未编号证明。唯一新完整非贡献者审稿为 [review-series-parallel-current-reverse-modulus.md](../work/review-series-parallel-current-reverse-modulus.md)。形成与实际作者接受记录为 [同名交接](../msg/series-parallel-current-reverse-modulus.md)。

模型是有限零场自由边界铁磁 Ising，边耦合有限且非负；平行边独立标记。两端网络由单边、仅共享一个关节的串联以及仅共享两个端点的并联递归生成。没有采用“任意指定端点的 treewidth-two 图”等未经证明的类别等价。

令 a,c 是不同端点，r=G_ac；n1,n2,n3,n4 是四份独立 vacuum currents，X=n1+n2，Y=n3+n4。定义

\[
 A=\mathbb P\big(C_X(a)\cap C_Y(c)\ne\varnothing\big).
\]

本批次证明了对每一个上述有限网络、每一个有限非负耦合选择同时成立的界

\[
 r^2\le A\le E(r):=1-(1-r)^4\le4r.
\]

常数与网络大小、递归深度、最大度及耦合选择无关。下界来自 X 的 a-c 连通事件和精确 switching 恒等式。上界来自下面三个完整递推；没有假设 double-current FKG，也没有借用未经支付的删边或压缩单调性。

## 2. 闭合机制：完整奇偶 partition 和重叠项

单边 K 的 r=tanh K，两份 vacuum counts 的支持开率为 r²，因此 A=2r²-r⁴，且 E(r)-A=4r(1-r)²。

若两个块经一个关节串联，vacuum restrictions 独立，ac-source 在两块分别成为其两端源。令 p_i=r_i²，则

\[
 r=r_1r_2,\qquad
 A=p_2A_1+p_1A_2-p_1p_2.
\]

减项正是关节交会的重复计数。证明只在不同块之间使用独立性，没有把同一块的 crossing 与 intersection 当作独立事件。

并联时每份 current 的 block source labels 必须组成偶集合。设

\[
 d=\sum_{\lvert J\rvert\ {\rm even}}\prod_{j\in J}r_j
   =\tfrac12\{\prod_j(1+r_j)+\prod_j(1-r_j)\}.
\]

任何非空 label 都已经迫使所属 current 连接 a,c。交会失败因此要求四份 label 全空，真实概率是 d^{-4}。在此条件下，块 law 才成为相互独立的 vacuum laws，得到

\[
 1-r=\frac{\prod_j(1-r_j)}d,\qquad
 1-A=d^{-4}\prod_j(1-A_j).
\]

该四次方使 E(r) 在并联下精确闭合。串联闭合由手工可核的因式分解

\[
 E(rs)-s^2E(r)-r^2E(s)+r^2s^2
 =rs(1-r)(1-s)\{4+rs(3-r-s-rs)\}\ge0
\]

支付。三步组成完整的有限结构归纳。

## 3. 实际有源 law 的一个精确实现

在核心端点 a,c 分别加新叶 b,d，叶耦合 L_b,L_d 严格正且有限。取实际 sources 为 ab、cd、empty、empty 的四份独立 currents。

叶点度一固定其唯一边的奇偶；sinh/cosh partition 逐项消去后，每一份 current 限制到核心都是原耦合 vacuum law，且四份限制仍相互独立。这是实际有源 law 的精确分解，没有 source-prior 近似或换温。

于是实际两流连通概率 q_true=r²，而增强交会概率 q_aug=A。叶点上的交会已经包含其根端点上的交会，故删去叶点不会丢失额外事件。定理给出

\[
 q_{\rm true}\ge
 \bigl[1-(1-q_{\rm aug})^{1/4}\bigr]^2
 \ge q_{\rm aug}^2/16.
\]

场论中的四点截断相关仍是

\[
 -U_4(a,b,c,d)=2G_{ab}G_{cd}\,q_{\rm true},
 \qquad G_{ab}=\tanh L_b,\quad G_{cd}=\tanh L_d.
\]

因此概率比较没有取消四点函数的外部二点归一化。叶耦合趋零时，这两个因子不能忽略。叶耦合恰零会使对应 source partition 为零，归一化 source law 不存在，故该有源定理明确排除该情形。

## 4. 已有成果与本批次的关系

unit 3.3.5 的固定版本 current-intersection.md 已经给出同耦合长桥

\[
 q_{\rm true}=q^m,\qquad
 q_{\rm aug}=q^m[1+m(1-q)].
\]

其比值无界，否定图一致的线性逆比较；这不是本批次发现。新定理与该反例相容，并在指定网络类别中支付一个非线性模量。不同边耦合的串联式也由精确递推覆盖。

直接 peer 基准固定于 commit e65a905a567399d70d277ba2c0201ba14aa859e0。CI549 的 root 与 peer032 实际全文读取，以及审者此前全文/本轮指定重读，分别按交接和审稿记录。peer032 另全文读 SCO460；root 不把该读取计为自身全文读。SCO 既有单簇删域接口不被重新包装为本批次新结果。

root 对同一 pin 的 triangle-block-current-domination.md 仅实际读1–175，作为归属边界：其 signed-field、likelihood-weighted complete-component domination 与本稿的 vacuum-root intersection 不是同一个命题。本批次不依赖该稿，不声称全文采用或全仓优先权。

Primary ADC 官方 arXiv:1912.07973v4 的 current 定义和 switching 提供经典背景。作者实际必要读取范围见交接；审者的实际范围独立记录于审稿§2。SPR6 的必要 switching 特例已在主稿内以单位边双色计数完整证明，所以新包络并不把 ADC 的增强方向反用。Lupu–Werner 的 single-current 加 Bernoulli FK 表示不是本证明前件，也未被改写为 double-current 表示。

## 5. 完整审查和真实接受

形成作者是 root / Lacia 与 peer032。audit_response 是本对象唯一新的完整非贡献者审者。审者曾筛查一般逆模量及 H2-vacuum 卷积，故本审查明确非盲；但未参与本稿递推、包络或 source-leaf 证明的形成，其旧筛查也不是本稿前件。

正式冻结主稿为21,703 B /337 LF，blob bc76ec3d01d0689bdb8b4fa58a651eb5efa188fd；审前交接为11,473 B /125 LF，blob716a43cdaa840e9c26944a74128a06fb8bdd899e。形成期转义字符修复发生在正式冻结前，随后作者与 root 对修复后全文重新实际读取；没有将该修复虚记为审稿 R1。

root 对最终主稿的实际全文读取及元数据后独立时钟为2026-10-13 02:42:32 UTC，对全部 pre125 的对应时钟为02:46:02 UTC。审者正式完成全部主稿、pre、SPR1–31及全部未编号证明的审查，保存 review 后实际读回1–100/101–121、核三件身份，独立时钟02:51:12 UTC。结论为完整 scoped PASS，无必须数学或来源修订，无R1。

review 为17,782 B /121 LF，blob d909c7556672cfcc6503794cb70f53ff38af93ff。peer032 全文读1–80/81–121并核身份后，于02:52:07 UTC真实 ACCEPT；只追加 LF126–137，读回和前缀核验后时钟02:53:00 UTC。root 全文读review121及该附录、核三件身份和pre前缀后，于02:56:26 UTC真实 ACCEPT。

root 的接受仅追加 LF138–146，原125LF与原137LF两个前缀精确保留；新增段实际读回、身份核验后时钟02:57:23 UTC。最终 hand 为14,189 B /146 LF，blob be6ded53e360cdb1880cb44d82ffc2b133018bc5。main与review未改变。两位作者接收均不增加独审票。报告写成后的实际读回和发布不在本文预记。

## 6. 对原始目标的准确贡献与剩余缺口

本定理排除该有限网络类别中 q_aug≥η>0 而 q_true→0 的序列，即使边数、循环秩和递归深度增长。这说明已有长桥线性反例本身并不否定合适的非线性比较。

三个接口仍必须分别支付：

1. 从两端串并联类别到一般有限铁磁图的 vacuum 交会比较；
2. 从叶边制造的 sources 到四个一般内部 sources 的实际归一化 law；
3. 将合适的有限图比较用于原最近邻 Z³ 临界态的四个宏观 source 区域，并得到固定纯幂场归一化下不消失的截断四点幅度。

原最近邻 Z³ 不是上述串并联递归网络，任意嵌入子图也不允许自动向整图转移该交会不等式。即使第一个接口成立，第二和第三个也不随之自动成立。

本批次没有证明原模型的固定纯幂归一化、全正实网格唯一极限、全部 Schwartz 混合矩收敛、非高斯性、完整 OS（含 clustering）、分离点光滑核、单位 Riesz 协方差或完整 Möbius/SCT 协变。条件 H2、Gaussian 分支、先前 field-driven rate 与净删除减补偿估计都未被提升为无条件结论。

## 7. 连续研究与发布边界

上一批次040已由独立远端读取确认发布：commit9ccfb541d3f8a832137ec1d4a69ba93993e58c77，实际父提交8e22da81d91f6695bdd3f42f0d6ca2a3779c8701，提交时间2026-10-13 02:23:58 UTC，独立验证完成02:24:18 UTC。本批次收录其真实收据，不把它误写为041父提交。

Forum 的037–040合并帖子已发布并实际逐字读回：issue17 comment6136870028。本批次归档该已发生交流；帖子没有采用当时未审的041/042结果。

只计划修改本unit路径。发布将以最新实际远端父提交为基底，保留所有其他unit及本unit旧有非README对象；新README只添加041前缀并精确保留040及以前历史。实际候选tree、预期父提交更新和独立compare结果须在真正发生后另记。原目标始终OPEN。

