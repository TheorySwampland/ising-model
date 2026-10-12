# PML 完整独审、实际作者接受与真实核对

**Unit：Ising 3.3.2。** 本页保存 PML 的一份完整非作者报告、实际作者接受和审查者随后真实核对。
主稿的数学共同形成者为 `/root/successor_intake_audit` 与 `/root`；
完整非作者审查者为 `/root/microscopic_response_independent_review`。
包装者 `/root/successor_intake_audit` 同时是形成作者，包装不增加独审票。

## 当前实际闭环与读取入口

[Canonical 主稿](complete-current-deletion-parity-matching-bridge.md) 只改原稿的状态文字及九个 pinned source 链接。
其所有 display、inline math 与 PML1–PML25 均逐字保持；
[批次报告](../output/batch122-report.md) 解释准确数学结果与剩余关口。

| 原对象 | Bytes / LF | Git blob | 实际状态 |
|---|---:|---|---|
| PML 原作者主稿 | 26,335 / 636 | `961964ee9bfc5bc272cd55ae3540f11d18ec2bc9` | 全文独审绑定，零修订。 |
| 完整非作者报告 | 36,212 / 279 | `df6024e3d4b8fa55e5dd505ed1e5a274ead1ed90` | PASS，强制修改0，覆盖 PML1–25 和全部未编号证明。 |
| 实际作者接受 | 11,876 / 218 | `a2caefdcdf6ce77177d11f8b9ffa936c6db134b8` | 形成作者实际读完完整报告、来源台账和冻结后接受。 |
| 审查者真实接受核对 | 8,473 / 84 | `eaffafb961c09cd245e5f6b66e1d9b0ea2042067` | 实际完整读取接受与其冻结，核主稿 / 报告 / 接受及原冻结成员。 |

作者实际接受正文完成自读后检查点为17:29:37 UTC；
其接受冻结完成自读后为17:30:08 UTC。
审查者真实核对在17:30:47 UTC完成。
root 的实际完整接收及共同作者接受 checkpoint 为17:55:42 UTC，原记录72 LF及其15 LF身份核对现已原样归档。
包装者已亲自全文读完这两份实际记录；root 的形成及接收仍不增加独审票。
该记录中实际接收的具体来源范围原样保留，canonical 提交与远端读回仍待 root 实际执行。

## 原字节和原路径怎样定位

[原始记录档](../input/batch122-source-records.json) 保留全部声明成员的完整 `original_utf8`；
[精确索引与映射](../input/batch122-source-index.json) 对每个原路径给出 record id、JSON pointer、
bytes / LF / Git blob / SHA-256、canonical 状态 / URL 的完整可逆替换和本页原样 span。

下列三个 fenced Markdown 块各含一份**未经 URL、措辞或格式改写的完整原文**。
fence 是包装文字，不属于原成员。原文内的相对 intake 路径是历史来源坐标，
按索引的原路径映射定位；不会将这些历史坐标改写成当前不存在的相对网页。
所有 raw 成员也在 JSON 中原样保存，反解后逐字节等于接受所绑定的版本。

有限完整奇簇匹配比较 credit 给 peer Ising 3.3.8 的 PM / B36 原稿、完整审查及真实作者接受。
本 unit 新闭合的是遮罩 `L_K(z_C)=d_C`、完整触碰分解、
固定正温度的 free FK / vacuum / full-source passage，以及原严格次临界根 current 测度下的 inverse-half 证书。
peer 的 critical history prior 没有替代本 unit 的原 susceptibility measure。

EFNR / LNR 的实际接受、LNR raw-to-canonical 的13个精确 URL 映射，
作者及审查者来源台账、形成前只读 B36 接收和各历史 pending 状态均有原记录。
四个既有大型 batch100 / batch102 容器继续按固定 a55 pin 的精确路径与身份引用；
四个用到的原 `original_utf8` 成员已完整保存在本批记录档，没有用 published 状态代替实际接受。

本页证明范围只到 PML 的真实闭环。joint small-loss tail、susceptibility mass、
正 Binder及原始非高斯共形极限仍未解决。
数学程序、数值、模拟、CAS、旧 checker执行次数为0；这里只做文档字节、索引与链接工作。

## 完整原始非作者报告

~~~~markdown
# PML 完整独立审查：原始完整电流删点损失的奇偶匹配桥接

**Unit：Ising 3.3.2。审查者：/root/microscopic_response_independent_review。形成者：/root/successor_intake_audit 与本 unit 的 /root。日期：2026-10-12 UTC。**

**完整结论：PASS。零项必改。** 本报告覆盖冻结 PML1–PML25、全部未编号证明、原始测度与归一化、有限孔洞及完整电流的两次不同极限、所有来源采用和未解决范围。通过的是准确的辅助平均删损失下界及原始逆半次积分上证书。原始三维临界 Ising 非高斯共形标度极限问题仍然开放。

## 1. 精确对象、真实阅读及独立性

被审对象为 [冻结 PML 主稿](../parity_matching_loss_bridge/complete-current-deletion-parity-matching-bridge.md)，**26,335 B / 636 LF / 0 CR**，Git blob **961964ee9bfc5bc272cd55ae3540f11d18ec2bc9**，SHA-256 **1d53cb8847f4783dc4ea123a0e89f6834c99ea36a1e75b3f5ea401da642fde81**。初始完整副本 [pml-author-v1.md](sources/pml-author-v1.md) 与它逐字节相同，保留原始版本；没有作者修订或由审查者改写作者主稿。

我亲自连续读取全部 636 LF，显示区间为 1–330、331–636，无遗漏。另完整读取作者 formation/source record 的 252 LF、作者来源台账 432 LF、作者冻结记录 171 LF、source identities 98 LF。初始身份核对重新计算了冻结表的全部 13 个成员及冻结记录自身；字节、换行、Git blob、SHA-256 均吻合。其证据是 [初始身份记录](initial-identity-verification.json)，不以身份一致冒充语义阅读。

在 PML 冻结前，我只收到另稿 GT 的接收协调，以及 PML 正在共同形成、已完成作者自读、将冻结并另行委托的状态信息。我没有提供 PML 的候选命题、遮罩源构造、匹配证明、极限方法、修订或主稿文字；第一次收到本次具体证明要求和精确对象是在作者冻结后。此前 MO、GT 的独审及已读原始损失来源使这不是对研究背景完全盲审，但不构成 PML 的形成贡献。旧 MO、GT 票不计入本稿。

作者台账明确列出 root 与 successor 的平行同构造、遮罩源对齐和真空奇偶观察，故二者都不能供给本稿独审票。我未把两位形成者的互相接收计作独立证明。各 unit 依实际假设、证明、来源评价，编号没有等级意义。本文也不是对 peer PM 的第二张完整独审票。

为另行挑战边界，我在冻结后委派了只读补充者 /root/microscopic_response_independent_review/pml_fixed_hole_challenge。它实际全读 PML、PM 三对象、FH 主稿及 EFNR 主稿/完整报告，对 PML6–15、18–25 未发现必改；其 17:13:03 UTC 核对仍绑定同一主稿。它未修改文件，未提供形成修订。本报告的全部主稿和直接来源均由我本人实际阅读并重构，不以该补充者代读；该补充检查不增加第二张整稿票，也不转移它或来源作者的其他阅读身份。

## 2. 直接来源、真实接受与字节绑定

作者冻结的九份 direct bodies 都位于其 sources/，来源提交为 **a55f101d6bedfb2343391a50de0b8e6659af19f8**。我在本次 PML 审查中亲自重新全读这九份，共 **179,980 B / 2,937 LF**；没有把作者此前阅读继承为自己的阅读。下表列出实际完整对象；全部 SHA-256、路径和读取区间另在本报告配套来源台账中保存。

| 直接来源 | 字节 / LF | Git blob | 本次使用 |
| --- | --- | --- | --- |
| [PM 主稿](../parity_matching_loss_bridge/sources/peer338/work/parity-cluster-matching-response-batch-36.md) | 19,878 / 524 | 4e3f9737daefded8f2596191bc3c884f931dbda1 | 有限同图完整源平方、精确密度、奇簇完整匹配、有限正系数平均 |
| [PM 完整独审](../parity_matching_loss_bridge/sources/peer338/msg/review-parity-cluster-matching-batch-36.md) | 14,153 / 274 | f11717bb1fd0e488248a111ba080f7e5fec2729d | 实际整稿审查及其来源、角色和范围边界 |
| [PM formation 与实际接受](../parity_matching_loss_bridge/sources/peer338/msg/formation-parity-cluster-matching-batch-36.md) | 16,568 / 290 | 08a94e54f16f85fe01aeec6b0a74dbf1e1f777c1 | 真正 45 LF 接受附录及未改的 245 LF 原形成前缀 |
| [FH34 主稿](../parity_matching_loss_bridge/sources/peer338/work/full-fk-cluster-response-batch-34.md) | 22,559 / 544 | 7e2857636973a31d2dda42f9385ef59c10450a8f | FH3–6 的完整边损失、裁切、实际上方边缘和精确密度 |
| [EFNR 主稿](../parity_matching_loss_bridge/sources/own332/work/exterior-field-normalizer-loss-and-subcritical-response.md) | 25,009 / 333 | 33db3c7b16e49cdc48149081f70bf2f6e1fd7d93 | 完整诱导孔洞、触碰分解、原 factorial current、固定亚临界完整分量 |
| [EFNR 完整独审](../parity_matching_loss_bridge/sources/own332/work/review-exterior-field-normalizer-loss-and-subcritical-response.md) | 27,442 / 182 | 906af4a9cf80377afe8d741fc6e158fb4f54be89 | 原归一化、局部 count-vector 与完整分量/端点极限的已审接口 |
| [LNR 主稿](../parity_matching_loss_bridge/sources/own332/work/log-normalizer-inverse-deletion-loss.md) | 12,659 / 197 | cb700ef91476b08e23c8a2c00dae50aa509c39f6 | 原始 \(C_R,\lambda_R,\beta_R,\nu,\mathcal J\) |
| [LNR canonical 完整独审](../parity_matching_loss_bridge/sources/own332/work/review-log-normalizer-inverse-deletion-loss.md) | 24,536 / 157 | 5418ac2eb3ea5785fcb9cf7be636aa7d32a6a99b | 原 inverse-half 目标及固定参数极限 |
| [EG 当前 canonical 主稿](../parity_matching_loss_bridge/sources/own332/work/endpoint-confinement-and-original-inverse-loss-bound.md) | 17,176 / 436 | 1e3d01e5b75d7a3d48399926c282c09922ab61d0 | EG12–13 的完整触碰机制及高斯平移式；本稿再次直接证明 |

PM 主稿分 1–280、281–524 读取，完整报告 1–274，FH 分 1–280、281–544。首次合批显示截断了 PM formation 中的一小段，我随后将全部 1–290 独立重新显示读完，不以第一次截断输出补齐。EFNR 主稿分 1–180、181–333，完整报告 1–182。LNR canonical 报告一次合批中部被截断，随后用完整 1–79、80–157 重读恢复；LNR 主稿 1–197，EG 1–225、226–436，均完成全部正文。

**PM 实际接受已核。** peer 的形成者是其 /root/linear_response，独审者是其 /root / Lacia；这不是本 unit 的 root。PM 报告记录 15:40:51 UTC 完成，真实接受附录记录 15:48:06 UTC 全读 274 LF 报告并接受零必改，主稿和报告均保持精确身份。当前 290 LF formation 的前 245 LF 实际字节重新散列为 14,220 B、blob 579a5bde7ea80a98f0ee24d9d197ec5d6a5afcb9、SHA-256 558b394ce3d10aa0a411547c22056e0fd90362d31f583a1ba7eaa4085f4074e4，与报告绑定的原提交前缀一致。该核对是当前文件的完整 literal prefix 重构，不虚构另行取得历史 blob。主稿历史 pending 文本不抵消已发生的后续接受。

**EFNR 实际接受已另行全文核。** 在我要求定位既有接收记录后，形成作者只读取得固定提交档案中的原记录，未修改冻结成员。我亲自完整读取 [EFNR 实际接受](sources/efnr-actual-author-acceptance.json) 的 104 LF：5,253 B，blob 1f36e85b48d811b3647526a4ec9d586a02c7a9bd，SHA-256 9a5911001cf88d965ed602d4250733b91ade8a4b589da136674e682a99441bf5。它创建于 2026-10-11 22:27:05.449787 UTC，明确记录原作者实际全读 182 LF 独审、716 LF 台账、412 LF 冻结并接受零必改；其主稿和独审正是上表未变对象。我没有把该作者的长台账、primary 读取记为自己的新整读。

**LNR 的 raw 与 canonical 接收已完全对齐。** 我亲自完整读取 [原始最终独审](sources/lnr-original-complete-review.md) 全部 157 LF，分 1–80、81–157；它为 22,894 B，blob 94985d708d56bcd00179056e97a86615418d2599，SHA-256 9cf465cca802833e4482c81f29068b7036adbe610ebf612b682d8dbedf6bd2f1。另全读 [实际作者接受](sources/lnr-actual-author-acceptance.md) 的 43 LF：8,118 B，blob 80c2a60aed229c4b7b053cef53526b7cbab85a58，SHA-256 30b94df04bbd3f088cdd903a67860055db8c834a1e2f6b886e46759caceb2063；以及 [其真实冻结](sources/lnr-actual-acceptance-freeze.json) 的 41 LF：1,715 B，blob 0166b47e857c792be16bd45afa6a9b2a117a55f1，SHA-256 c3cb68ca7cf52eeb63baa3009172e4976672c98cdfe7250e6abf5972e35a694d。冻结时间为 2026-10-11 23:41:09.357010 UTC，确认实际整读最终接受。接受明确绑定 raw157 全文、零必改及未改主稿，允许随后纯 URL 搬移而不预证其发生。

我完整读取 87 LF [既有 URL 映射](sources/lnr-review-url-relocation.json)，亲自重构全部 13 个 Markdown target 的 forward 与 inverse，得到 canonical 全字节相等、raw 全字节相等、所有非 URL 字节相等。没有以“数学大概不变”替代这一绑定。原 raw 接受适用的是精确原报告；已验证的纯 URL 搬移才把它与上表 canonical 页面对应起来。

这些新增原记录确实来自固定档案成员。我重新核对四个容器、全部已提取对象的字节身份；逐字节比较 four original_utf8 members 与实际提取正文；核对 URL map 与源 index 的精确成员相等。证据为 [新增接收身份核对](additional-source-reception-identity-verification.json)。长 container 仅作结构、成员抽取和哈希检查，未全篇语义读取，也不转成数十篇新来源阅读。远端只读提取由形成作者执行；我不把其网络取回记为自己的另一次网络访问。我的核对是本地重算和精确成员对比。

**EG 已有接受保留而非重复虚构。** 我此前在 GT 审查真实全读 EG author-v2 436 LF、最终独审 345 LF、实际接受 133 LF；本次重核分别仍为 blob d1c1b3b102679d91ea8f3e6d9c2b2d9843353130、760e303f5850bc153da5fb2617a1a6772efd61f9、5ed5616fc597475202f1cf8229f07f9b55a87afa。此次又全读上表 current436，完整显示并读完 [author-v2 到 canonical 的 literal diff](sources/eg-author-v2-to-canonical.diff)，只有状态、完整报告/接受链接和 CP 链接变化；没有证明变化。旧 report/accept 的完整个人阅读保留，身份复核不冒充再一次新整读。

采用边界必须保留：FH 的全稿已读，但其独审/接受未由我本次新整读；FH 在此只供应已直接重构的 FH3–6，未采用其 bypass、history tail、PB 频谱输入或正宏观质量结论。EFNR 的局部 count 构造、one-visit switching、sharpness 保持其明示 HP/CL/NW/ZCC 与 sharpness 祖先合同；我没有在本次重读这些全部 primaries。标准有限 FK 关联性、Edwards–Sokal 着色、free exhaustion 和有限 GKS 是证明已明列的输入。PM 的 SP/MH/HC critical history completion、BP、MB、PB 诸历史段虽在主稿中完整读到，均不是本桥的假设；没有继承 peer 的旧 SP 可得性、HC partial-read 或 primary 读取身份。PML 不使用 GT，未使用 LNR 的磁上界、四阶误差或 MR product 作为新证明输入。

## 3. PML1–PML3：完整删顶点与 ordered touch

有限原图是同温度 \(\beta>0\) 的 free Ising simple graph，所有删边图保留 \(V\)。\(K_C\) 必须包含每条至少一端在 \(C\) 的原边，既含内部边，也含实际电流计数为零的边；不是只删正电流边或探索查询边。这样 \(H_C=E(D)\) 上的 \(C\) 顶点全部孤立，\(D\) 的 spin law 正是其诱导自由图，耦合不变，没有 pin 或 wiring。

把 ordered variance 对分为 \(D\times D\) 和至少一端落在 \(C\) 的对，直接得到
\[
\Delta_C=V_E(f)-V_D(f_D)=d_C+T_C,\qquad
T_C=2\sum_{x\in C}f_xF_x-\sum_{x,y\in C}f_xf_yG_E(x,y).
\]
减去的最后一项修正了 \(C\times C\) 被前两份 ordered 行重复计数一次。对角保留，且主稿明确双和的集合条件不把它变成无序对和。\(f\ge0\)、\(G_E\ge0\) 支付 \(T_C\ge0\)；有限 GKS graph comparison 支付 \(G_E-G_D\ge0\) 于 \(D\times D\)，故 \(d_C\ge0\) 且 \(T_C\le\Delta_C\le V_E(f)\)。

这完整重现所引用 EFNR3、22，而非只读取标题。\(C=\varnothing\) 时 \(T=d=\Delta=0\)；\(D=\varnothing\) 时 \(d=0,T=\Delta=V_E(f)\)；\(f=0\) 时各量为零。后文原始根分量非空且 \(w_R(0)=1\)，不会把这些零源边界误带入逆函数分母。

## 4. PML4–PML8：同一删图上的有限匹配定理

### 4.1 完整 source square、奇簇和最小匹配

\(S_z^H=\sum_Q(\sum_{x\in Q}z_x)^2\) 与 \(I_A^H\) 都在同一固定图 \(H\) 上。源非负且包括零值；重复 spin labels 先在 \(A\) 中模二约去。独立公平簇着色给出 \(\varphi_H I_A^H=G_H(A)\)。\(I_A^H=1\) 时任意进一步并簇仍由偶簇并成偶簇，因此该事件 increasing；这不是声称 HT parity configurations 本身单调。

有限偶集 \(A\) 的奇簇数是偶数 \(2k\)。全部奇簇都必须留在列表，包括源质量为零的簇。对于非负有序质量，最大 \(M\) 若与 \(x\) 配对、最小 \(m\) 与 \(y\) 配对，则改为 \((M,m),(x,y)\) 使旧 product sum 减新 sum 等于 \((M-y)(x-m)\ge0\)。若 extremes 原已配对，直接删去它们。归纳得到 PML5 的反向排序最小值和准确的外层系数二。匹配 cross products 属于总非负质量平方，故 \(0\le\mathfrak m_A^H\le\|z\|_1^2\)。零列表给零。

### 4.2 原 FK 边缘与原 HT vacuum 的同一精确 normalizer

这里可以直接重构 PML6 的实际 FK 密度。条件于 \(H\) 的开边簇，对 \(K\) 中新边求和；令 \(p=1-e^{-2\beta}\)，旧簇独立公平着色为 \(\sigma\)。对应因子为
\[
E_{\rm colors}\prod_{e\in K}\big[(1-p)+p\,1_{\{\sigma_{e_-}=\sigma_{e_+}\}}\big]
=(1-p/2)^{|K|}E_{\rm colors}\prod_{e\in K}(1+t\sigma_{e_-}\sigma_{e_+}),
\]
其中 \(t=p/(2-p)=\tanh\beta\)，\(1-p/2=(1+t)^{-1}\)。展开右端并着色平均，得到 \((1+t)^{-|K|}\sum_{B\subseteq K}t^{|B|}I_{\partial B}^H\)。配置无关前因子归一化时消去，故原 \(\varphi_E\) 的实际 \(H\)-edge marginal 恰为
\[
d\psi_K=\frac{\mathscr D_K}{Z_K}d\varphi_H,\quad
\mathscr D_K=\sum_{B\subseteq K}t^{|B|}I_{\partial B}^H,\quad
Z_K=\sum_{B\subseteq K}t^{|B|}g_{\partial B}^H\ge1.
\]
\(B=\varnothing\) 支付最后的下界；循环 \(B\) 和空边界都保留。该推导也核实 FH3–6 的原上方边缘，未把真实删图自由律替换为上方边缘。

令 \(Z_A^{\rm HT}(J)=\sum_{\partial\eta=A,\eta\subseteq J}t^{|\eta|}\)。把每个原真空 \(\eta\subseteq E\) 唯一分解为 \(B=\eta\cap K\) 和 \(\eta\cap H\)，后者边界为 \(\partial B\)，于是
\[
Z_\varnothing^{\rm HT}(E)=\sum_{B\subseteq K}t^{|B|}Z_{\partial B}^{\rm HT}(H),\qquad
\mathbf P_E^{\rm HT,\varnothing}(\eta\cap K=B)
=\frac{t^{|B|}g_{\partial B}^H}{Z_K}.
\]
这里用了 \(g_A^H=Z_A^{\rm HT}(H)/Z_\varnothing^{\rm HT}(H)\)。因此 PML7 是实际 label marginal 的等式，\(\mathsf q_K\) 的质量确为一；没有用粗糙 \((1+t)^{|K|}\) 上界替代 \(Z_K\)。零 \(g_A\) 项系数为零，不需要零概率条件律。

HT vacuum 是普通 \(t^{|\eta|}\) 的边位形律；后文生成原根分量的是两个各有源 normalizer 的 factorial currents。主稿没有把两类律说成同一个采样实验。此处原 vacuum 与 fresh \(\varphi_H\) 独立抽样是明确构造的乘积实验，不强认某个其他命名 HT–FK coupling 的联合分布。

### 4.3 只在未条件化律上用关联性，完整并簇付匹配费用

若 increasing 事件 \(I\) 的概率 \(g>0\)，有限 FK association 对所有 increasing \(F\) 给 \(E(F\mid I)\ge EF\)。在有限 partial order 上，把 lower state \(x\) 与所有 \(y\ge x\) 连接。任意 lower 集 \(T\) 的邻居为其 upward closure，满足
\[
\mu^-(T)\le\mu^-(\uparrow T)\le\mu^+(\uparrow T).
\]
这些 weighted Hall 不等式保证 total mass one 的非负运输；source/lower 和 upper/sink 边取真实边际容量，允许的内部运输边取容量一已足够，因为总需求为一。已全读的 PM 证明将内部容量写为无限，两种取法在这里等价；主稿的 unit-capacity 描述不需要、也不允许把边际容量误设全为一。由此得到单调 coupling，没有使用条件律自身的 FKG。

取上方满足 \(I_A=1\) 的该 coupling。每个 upper cluster 是若干 lower clusters 的并，其 lower 奇簇数必为偶数。逐 upper cluster 将这些奇簇任意成对；所有被选配对合起来是 lower 奇簇完整 perfect matching。完整 source-square 增量是 \(2\sum_{i<j}m_im_j\)，包含所有选中乘积且其余项非负。因此耦合样本中的点态差至少是 lower 配置的最小匹配费用。平均并乘 \(g_A\) 得
\[
\operatorname{Cov}_{\varphi_H}(S_z^H,I_A^H)
\ge g_A^H\,\varphi_H\mathfrak m_A^H.
\]
若 \(g_A=0\)，二边都是零；若 \(g_A=1\)，lower 配置几乎必然没有奇簇，费用和 covariance 同为零。再乘 \(t^{|B|}/Z_K\) 求和得到 \(\mathcal M_K\le R_K\)。从原 FK 样本裁掉 \(K\) 只会使非负源平方变小，故 \(R_K\le V_E(z)-\varphi_HS_z^H=L_K\)。PML8 全部方向、系数和实际 law 均成立。

peer PM 的两个限制检查与这里相关：删去零质量奇簇会在两个独立边的例子中错误制造正费用；在另一张图的 parity 事件上对固定更小图的 source square 用同式也会失败。PML 的应用保留完整奇簇，且始终只用同一个 \(H_C\)，所以没有触犯它们。其有限 theorem 以明确证明采用，不以 peer 原 PASS 代替以上重构。

## 5. PML9–PML12：遮罩源准确支付 surviving-pair loss

用 \(z_C=f1_D\)，则 \(H_C\) 上孤立 \(C\) 顶点源质量为零；因此
\[
\varphi_{H_C}S_{z_C}^{H_C}=V_D(f_D),\qquad
L_{K_C}(z_C)=V_E(f1_D)-V_D(f_D)=d_C(f).
\]
这就是实际目标对齐。PM 只下界完整 edge loss；主稿没有把它直接冒充完整 vertex loss，而是在准确 surviving source 上使用它。定义 \(M_C=\mathcal M_{K_C}(z_C)\)、\(\mathcal R_C=R_{K_C}(z_C)\) 后，有限结论为
\[
0\le M_C\le\mathcal R_C\le d_C,\qquad
T_C+M_C\le T_C+d_C=\Delta_C\le V_E(f).
\]
匹配费用只占 surviving-pair 部分，整个 touch \(T_C\) 另加不会重复。这里对每个确定 \(C\) 成立，不要求 \(C\) 先来自某个 current exploration。

未遮罩源的一致性检查同样准确。对 \(H_C\) 上任意位形，
\[
S_f^{H_C}=S_{z_C}^{H_C}+\sum_{x\in C}f_x^2.
\]
这个确定项在两律 response 中抵消，给 \(R_{K_C}(f)=\mathcal R_C\)；在完整边损失中则留下 \(L_{K_C}(f)=\Delta_C-\sum_Cf_x^2\)。这是 diagonal correction，不能删掉后把 edge loss 与 full vertex loss 等同。

对 \(\mathsf q_{K_C}(B)>0\)，有 \(g_{\partial B}^{H_C}>0\)。若其 parity set 含某个孤立 \(x\in C\)，则该 singleton 永远为奇簇，\(g_A\) 必为零，矛盾。故所有有系数项的奇簇在 \(D\)，那里 \(f=z_C\)，从而 \(\mathcal M_{K_C}(f)=M_C(f)\)。原真空的另一个核对是 \(\partial(\eta\cap K_C)\cap C=\varnothing\)：每条 incident edge 都在 \(K_C\)，原 vacuum 在每个 \(x\in C\) 的总奇偶为偶。这个观察加强真实解释，但不是遮罩证明的附加前提。

## 6. PML13–PML15：固定有限孔洞、任意固定温度与完整可求和源

本节先固定有限 \(C\)、有限 \(\beta>0\) 和非负 \(f\in\ell^1(\mathbb Z^3)\)；这里不需要 \(\chi_\beta<\infty\)。最近邻图使 \(K_C\) 有限。盒足够大后包含 \(C\)、所有邻点、\(K_C\) 与任意暂取的有限源支持 \(S\)，故有限图删除边集就是固定的完整 incident 集。

原 free FK 与固定 \(K_C\)-deleted free FK 分别在递增盒下作单调耦合。对于有限 marked set \(S\cup V(K_C)\)，极限中任意一对若连接，存在有限开路径，且其所有边最终已在某个盒中开；不连接的对从未连通。因此有限分区最终稳定。有限源平方、parity 和 matching 都是该分区的有界函数，即便函数并非 increasing，也按 bounded convergence 传期望与 covariance。只有有限个 \(B\subseteq K_C\)，其系数和 normalizer 因而全部传递；\(Z_K\ge1\) 防止分母问题，不对零 \(g_A\) 作极限条件化。

response 的上方律得到单独识别：先沿原 full FK 的递增耦合取样，再限制到 \(H_C\)。受限连接仍有有限路径见证，极限就是原 infinite free FK 的真实 \(H_C\) marginal。有限密度等式在每个 cylinder 观察量上通过，因为涉及的有限边位及 parity 分区联合收敛。概率律在 cylinders 上相同，故在整个配置 sigma algebra 上相同，进而可用于有界可测 \(S\)。这里只收敛下方 free deleted law 而忽略上边缘的漏洞不存在。

源尾控制对实际有限盒序列一致。写 \(W=\|f\|_1\)、\(\delta_S=\sum_{x\notin S}f_x\)，对任一 partition 的簇质量 \(m_Q'\le m_Q\)，有
\[
\sum_Q(m_Q^2-(m_Q')^2)\le2W\sum_Q(m_Q-m_Q')\le2W\delta_S.
\]
对任何 fixed perfect matching，准确恒等式
\[
m_im_j-m_i'm_j'=(m_i-m_i')m_j+m_i'(m_j-m_j')
\]
连同每个簇只出现在一个配对中，给外层二倍的 cost 差至多 \(2W\delta_S\)。odd-cluster list 由 \((A,\omega)\) 决定，不随源截断删去零质量成员，所以截断前后确在同一有限匹配集合上取 minimum；两个 minima 的差由同一个 uniform bound 控制。这证明 PML13 的两个准确常数。

先有限支持完成极限，再用对所有有限盒和无限律统一的 \(2W\delta_S\) 支付尾，便得到实际 \(f|_{\Lambda_n}\) 序列，而不只是形式上的 iterated limit。所有普通双和另由 \(\sum_{x,y}f_xf_y=W^2\) 支配。于是 PML14 的 \(d,T,\Delta,M,\mathcal R\) 五个量均在固定 \(C,\beta,f\) 收敛，PML3、9–12 全部保留。无限 FK 簇可以存在；每簇源质量仍至多 \(W\)，有限 \(A\) 只标记有限个簇。本段既未条件化一个精确无限簇事件，也未假设 critical infinite clusters 缺席。

原 HT 真空律的构造不是借用 peer critical history completion。对任意固定有限边集 \(F\)，用 \(F\) 代 \(K_C\) 的 PML7 公式给每个 pattern 的极限概率；相应 parity correlations 的有限分区极限已支付。两个 finite edge sets 的边际一致性在有限求和下保留，故给出 countable-edge probability law。每顶点有限度使 even parity 为局部性质，它从有限 vacuum 通过。无需真空的每个分量有限、无需某探索完成。由精确 \(F=K_C\) marginal，
\[
M_C(f)=E_{\eta\sim\mathbf P_\beta^{\rm HT,\varnothing}}
        E_{\omega\sim\varphi_{H_C}}
        \mathfrak m_{\partial(\eta\cap K_C)}^{H_C}(\omega;f1_D)
\]
成立，二样本在固定 \(C\) 时独立。PML15 因而是实际两个概率律的期望，不是抽象未指定标签平均。PM 原稿写出的无限应用在 \(\beta_c\)，而这里逐步证明的 passage 仅用 fixed-\(\beta\) free monotonicity 和 source summability，所以扩展到每个固定有限 \(\beta>0\) 有实质证明。

## 7. PML16–PML19：回到原始完整 factorial currents 与端点测度

PML16 完整保留 \(w_R(x)=e^{-|x|^2/(2R^2)}\)、\(C_R=E_cX_{w_R}^2\)、\(W_R=\sum w_R\)、\(\lambda_R=C_R/W_R\)，以及 \(\beta=\beta_c-s/(6\lambda_R)\in(0,\beta_c)\)。每个 admissible real \(R\ge1\) 单独成立。\(w_R\) 完整可求和、根权为一，故 \(1\le C_R<\infty\)，并由 GKS 得 \(V_\beta(w_R)\le C_R\)。没有要求整数 \(R\)，没有以 rooted clock 替换 \(\lambda_R\)，也没有用新 susceptibility exponent 或全比例 GFR 估计作为此桥的前提。

每个 \(y\) 的两条 current 原始源分别为 \(\varnothing,\{0\}\triangle\{y\}\)，各有原 factorial 权重 \(\prod_e\beta^{n_e}/n_e!\) 和各自 source partition；complete union 按 \(n_1(e)+n_2(e)>0\) 连通，保留正偶计数。\(y=0\) 仅让代数源为空，不移除物理根。原有限测度确为
\[
\nu(A)=\lambda_R^{-1}\sum_yG_\beta(0,y)
        E_\beta^{\varnothing,\{0\}\triangle\{y\}}1_A(y,C),
\quad \nu(1)=D_\chi=\chi_\beta/\lambda_R.
\]
这里无 \(w_R(y)\)、无 source-pair variance probability normalization、无 peer history 核。

原 source-normalizer 用法可与已全读 EFNR14 再核：完整 \(C\) 的有限概率为 \(k^{0y}(C)Z_D(0)^2/[Z_E(0)Z_E^{B_{0y}}]\)，乘 \(G_E(0,y)=Z_E^{B_{0y}}/Z_E(0)\) 后是 \(k^{0y}(C)Z_D(0)^2/Z_E(0)^2\)，没有额外源分区或二的幂。PML 没有重新引入另一个 normalizer。与有场 ratio 的取消是 EFNR 已审合同；本桥不凭它宣称新的有场上界。有限零相关 channel 仅是零项，无需定义无源概率。

PML18 使用 EFNR18 的完整 one-visit switching，不是 path-selected 或 first-pair history 估计：
\[
G_{\Lambda,\beta}(0,y)P_\Lambda(z\in C)
 =G_{\Lambda,\beta}(0,z)G_{\Lambda,\beta}(z,y).
\]
固定 \((\beta,y)\) 后，一条固定正路径与 GKS 给 \(G_{\Lambda,\beta}(0,y)\ge g_y>0\)，可取路径的正 \((\tanh\beta)^{\ell_y}\)；\(g_0=1\)。在足够大盒求 \(z\) 和，因 \(G_\Lambda(z,y)\le1\)、\(G_\Lambda(0,z)\le G_\beta(0,z)\)，有 \(E_\Lambda|C|\le\chi_\beta/g_y\)。sharpness 只在这个固定严格亚临界 \(\beta\) 提供 \(\chi_\beta<\infty\)。因此 rooted nearest-neighbor component 出半径 \(m\) 盒的概率至多 \(\chi_\beta/(g_ym)\)。这个较弱但有效的计数下界足够，不要求最佳 \(m+2\)。

EFNR/ZCC 的采用输入是每个固定源 finite count-vector 在 total variation 下收敛。先对固定内盒形成的根分量用这个局部输入，通过其有界大小；其期望仍被上述全分量界控制。再增大内盒，monotone convergence 给极限完整根分量同样有限期望，故几乎必然有限。局部 source parity 因有限度通过；随后才在这个有限 complete component 的零切口上对 parity 求和，强迫 \(y\) 属于它。没有预用 desired source connection。\(y=0\) 时 switching 化为 \(P(z\in C)=G_\beta(0,z)^2\)，根照常存在。

固定 finite connected vertex set \(C\) 是整个根分量的事件，只要求其内部正 union 连通及所有 incident cut 边上两条 current 的计数为零，是 finite-coordinate event。局部 total variation 传其概率。固定内盒中候选 \(C\) 只有有限多个，uniform exit bound 同时控制有限盒和极限律的补集，故在 finite-component-set space 上获得 total variation。没有把它放大为整个无限 count configuration 的 total variation，未声称临界分量有限。

对每个固定 \(C\)，PML14 已传新匹配成本。\(T_C,M_C,T_C+M_C,\Delta_C\) 在每个有限含根盒以及无限律中均非负且至多 \(V_\beta(w_R)\le C_R\)。先限制到 high-probability 的有限个分量，再逐一用 pointwise convergence，补集由 \(C_R\) 控制，遂传固定 \(y\) 的新期望。最后用 summable \(C_RG_\beta(0,y)\) 传完整原端点行。\(g_y\) 不需对 \(y\) 统一，也无需 endpoint-average 的 \(|C|\) moment。

因此新增实验可在原 \((y,C)\sim\nu\) 之后，独立抽原 vacuum \(\eta\)，再按 \(C\) 抽 fresh \(\varphi_{H_C}\)；后者条件于 \(C\) 与 \(\eta\) 独立。finite vertex sets 可数，相关 probability kernels 直接可测，不需要未付的可测选择。新增样本没有生成或重新加权 \(C\)，joint finite measure 的质量仍是 \(D_\chi\)。积分 fixed-\(C\) 的 \(T_C+M_C\le\Delta_C\le C_R\)，除固定 \(C_R\)，正好给 PML19。

所有上述极限在固定 \(R,s\)、固定 \(\beta_R(s)\) 完成，再逐个评价任何 admissible real parameter family。没有临界一致紧性、增长尺度与盒极限互换，或无限有场 partition quotient。

## 8. PML20–PML21：完整触碰与高斯平移

令 \(A_C=\sum_{x\in C}w_R(x)F_x\)。完整图上 \(V_E(w_R1_C)\le A_C\)，因为后者还包括每个 \(x\in C\) 到所有 outside source 的非负项。因此 exact touch \(T_C=2A_C-V_E(w_R1_C)\ge A_C\)。这一步是 entrywise positivity，无需 deletion kernel 的半正定性。

对固定 \(x\)，改变量 \(z\mapsto x+z\)，用平移不变和 \(G_\beta(0,z)=G_\beta(0,-z)\) 配对：
\[
F_x=w_R(x)\sum_zG_\beta(0,z)w_R(z)\cosh(x\cdot z/R^2)
\ge w_R(x)F_0.
\]
固定 \(x,R\) 的 Gaussian exponential shift 仍绝对可求和；原式亦由 \(G\le1\)、\(\ell^1\) 源控制。所以配对和换序合法，对所有 real \(R>0\) 成立。乘非负 \(w_R(x)\) 求 \(x\in C\) 得 \(T_C\ge F_0\sum_Cw_R(x)^2\)。

原根分量有 \(0\in C\)，source-touch 包含全部 \((0,z)\) 和 \((z,0)\) ordered pairs，两次 root diagonal 只留一次，费用为 \(2F_0-1\)。因为 \(w_R(0)=G_\beta(0,0)=1\)、其余项非负，\(F_0\ge1\)。两个下界会重叠，合法结论确为
\[
T_C\ge\max\{2F_0-1,\ F_0\sum_Cw_R^2\}\ge1,
\]
没有错误相加。这是主稿对 EG12–13 的直接重建，不依赖 GT 的 growing component 论证，也不作 source-touch 的全新优先权宣称。

## 9. PML22–PML25：真实 inverse-half 上证书与联合小尾

定义 \(r_C=\Delta_C/C_R\)、\(a_C=(T_C+M_C)/C_R\)、\(b_R=(2F_0-1)/C_R\)。前述有限孔洞结果在实际固定根分量上给
\[
0<C_R^{-1}\le b_R\le a_C\le r_C\le1.
\]
\(b_R\le1\) 也可独立对 deterministic hole \(\{0\}\) 用 \(T_{\{0\}}=2F_0-1\le\Delta_{\{0\}}\le C_R\) 得到，不是假定某个特殊随机分量有正概率。

因 \(x^{-1/2}\) 递减，\(M_C\ge0\)，准确顺序为
\[
D_\chi\le\nu(r_C^{-1/2})
\le\nu(a_C^{-1/2})
\le\nu((T_C/C_R)^{-1/2})
\le D_\chi\sqrt{\frac{C_R}{2F_0-1}}<\infty.
\]
这是 PML23。新证书逐 \(C\) 不比 touch-only 证书差，但未证明严格改进，更未证明尺度一致改善。\(\nu\) 并非概率，左端与最后乘数必须保留 \(D_\chi\)，主稿确实保留。

finite-box inverse certificate 也真正传到这一行。即使有限盒没有全平移对称，root diagonal 已给 \(T_C^{(n)}\ge1\)，故 \(a_C^{(n)},r_C^{(n)}\in[C_R^{-1},1]\)。在固定 \(C_R\) 的紧区间上逆半次函数 bounded continuous。PML14 与 complete-component total variation 传 fixed-\(y\) 期望；\(\sqrt{C_R}G_\beta(0,y)/\lambda_R\) 支付最后端点和。这没有在有限盒误用无限态的更强 \(2F_0-1\) 下界。

\(\mathcal H_R(\eta)\) 是原 \(\nu\) 下 \(a_C\le\eta\) 的质量，亦即 \(T_C+M_C\le\eta C_R\) 的联合小值尾。\(a_C\le r_C\) 给 \(\{r_C\le\eta\}\subseteq\{a_C\le\eta\}\)，方向正确。对 \(b_R\le x\le1\)，
\[
x^{-1/2}=1+\frac12\int_{b_R}^1\eta^{-3/2}1_{\{x\le\eta\}}\,d\eta.
\]
正 Tonelli 因而给主稿的 exact \(\mathcal J_R\) 表达和
\[
\mathcal J_R
\le\mathcal J_R^{\rm match}
=D_\chi+\frac12\int_{b_R}^1\eta^{-3/2}\mathcal H_R(\eta)\,d\eta .
\]
常数项是 finite-measure 总质量 \(D_\chi\)，不是一。每个等号 threshold 对 Lebesgue 积分只影响单点，故闭事件没有漏掉/删去原子；\(x=b_R\)、\(x=1\) 亦然。若 \(b_R=1\)，原行上 \(a=r=1\)，积分为零。PML24–25 不需要 tail density、连续分布或任何 independence 假设。

## 10. 未支付范围和不得反向使用的结论

\(M_C\) 是固定原分量后，对原 vacuum 与 fresh deleted FK 的完整 conditional mean。已经证明的是 deterministic \(T_C+M_C\le\Delta_C\)。并没有逐辅助位形的 \(T_C+\mathfrak m_A(\omega)\le\Delta_C\)；把平均下界提升为每个 sample 的点态下界会越出定理。这一限定贯穿 PML10、15、19 与末节。

同样，\(\mathcal H_R\) 需要 \(T_C,M_C\) 在同一原 \(\nu\) 下的 joint small-tail 信息。正的 \(E_\nu M_C\) 本身不能给 inverse-half 上界：在概率化后 convex \(x^{-1/2}\) 的 Jensen 只供均值的下界，少量大值可以与很大低成本扇区并存。这里没有证明两成本独立，也没有把两边际尾相乘。

\(\mathcal R_C\) 是零场 FK outside-law response，不是 MO 的 field-dependent \(S_{\rm loc}(u)\)，没有从它导出后者或无限振幅积分的上界。原 \(\mathcal J_R\ge D_\chi\) 门槛未改变，\(D_\chi\) 的尺度界未支付；没有从上证书构造推实际 \(\mathcal J\) 的无条件发散，也没有证明 \((\beta_c-\beta)\chi_\beta\) 无条件发散。

本稿明确没有得到让 PML25 足够小的 original-\(\nu\) 联合尾估计。PML 提供新实际分母及其准确计算来源，不解决原磁性矛盾，不给正 Binder floor、固定纯幂指数与常数、唯一全网格 non-Gaussian field、全部 mixed moments 的原始全链结论、smooth separated Schwinger hierarchy、OS/clustering 或 Möbius/SCT 共形协变。

我另亲自全读本地 fixed problem 的完整 19 LF，实际为 2,617 B、blob 7f7d0bee3baa8946cc89352f467b0359255c72db、SHA-256 6ee00d4ccd62e342f83a70ab9cb077922828b7e29c2beca42c4eabc280e0301e。其要求的 \(\Delta_\sigma\in(1/2,1)\)、\(c>0\)、无子列的 \(\mathcal S'\) 全极限、所有 real Schwartz mixed moments、非高斯性及完整有限-domain Möbius covariance，都仍超出已证本桥。来源文本中的旧 2,616 B / 18 LF 身份不冒充本次实际本地文件身份；本次没有改 problem。

## 11. 全稿覆盖与审查处置

| 主稿范围 | 完整审查结果 |
| --- | --- |
| PML1–3 与有限边界情形 | complete incident deletion、free induced hole、非负源、ordered touch 与 surviving loss 精确分解有效 |
| PML4–5 | 同一 \(H\) 的完整 source square、mod-two parity、所有零质量奇簇、反向排序最小匹配与系数二有效 |
| PML6–7 | 真 FK marginal、精确 \(Z_K\)、全真空 HT pattern 分解及实际 \(\mathsf q_K\) 有效 |
| PML8 与 transport/merging 证明 | 未条件化 association、weighted Hall、全并簇费用、零/一概率分支、response/loss 方向有效 |
| PML9–11 | masked source 严格给 \(L=d\)，conditional mean \(M_C\) 只支付 surviving 部分，\(T+M\le\Delta\) 有效 |
| PML12 与 vacuum consistency | unmasked diagonal correction、response 抵消、\(A\cap C=\varnothing\)、两匹配量相等有效 |
| PML13–14 与全部体积极限段 | fixed finite hole、有限 partition、两侧实际 FK law、uniform \(\ell^1\) 尾及实际 \(f|_\Lambda\) sequence 有效 |
| PML15 | 原 free HT vacuum 的一致局部极限、finite-degree parity、独立 fresh deleted FK 与 fixed-\(\beta\) 范围有效 |
| PML16–17 | 原 full Gaussian、critical \(C_R\)、原 \(\lambda_R,\beta_R\)、factorial 双 current、physical root 及 mass \(D_\chi\) 保留 |
| PML18 与完整分量段 | 固定源 switching、sharpness、局部 count 到 complete component 的真实 TV、zero cut、endpoint domination 有效 |
| PML19 与概率核段 | 固定 \(C\) 的 auxiliary mean 先积分，原 \(\nu\) 不变，固定参数先后极限有效 |
| PML20–21 | 完整 touch、Gaussian cosh identity、\(2F_0-1\) ordered root 对以及 maximum 有效 |
| PML22–23 与 finite inverse passage | 正的实际分母、inverse-half 全部方向、质量系数与固定参数有限性有效 |
| PML24–25 | 原始 joint small-tail、exact layer cake、\(D_\chi\) 基准、闭 threshold 原子、\(b_R=1\) 有效 |
| 全部 sources/roles/limitations 未编号段 | 与实际阅读、原接受及所有 named ancestry 和剩余缺口一致；不继承他人整读或未付宏观结论 |

**最终：完整独立 PASS，必改清单为空。** 没有需要作者重写的数学、归一化、源律、极限或范围问题。新增 EFNR/LNR 接受的定位和 URL 原记录核对，是对既有来源接收史的补齐，不是 PML 主稿形成修订；原冻结 13 成员保持不变。

本次写入仅在 intake/parity_matching_bridge_independent_review/。root AGENTS.md 已完整读取，实际 818 B / 31 LF，blob 2307fb700e652810a5d9f9ca85c3753a826bf24f；AGENTS2 未读。没有 mathematical program、simulation、model enumeration、CAS、旧 checker 或形式证明执行。Python 仅用于 text/JSON、精确复制、字节身份、archive member 与 URL 文本重构。没有 peer、作者正文、canonical、导航或远端修改，没有 Forum 或外部 person-directed message。

本报告、其来源台账和最终冻结记录将在真实完整读回后冻结；这句话不预证尚未执行的读回。冻结后须由原作者实际完整阅读最终报告并接受，再由我本人全文读取该接受、重核 main/report/acceptance 三对象。本报告不预录作者接受、root 接收、canonical 采用、任何批次号、提交或远端读回。
~~~~

## 完整原始实际作者接受

~~~~markdown
# PML 实际作者接受：完整电流删洞损失与奇偶匹配桥接

Unit: **Ising 3.3.2**.

实际接受者：`/root/successor_intake_audit`，PML 共同形成作者之一。
PML 共同形成者为 `/root` 与本代理；完整独立审查者为
`/root/microscopic_response_independent_review`。

## 1. 此次接受已经实际发生

我已亲自逐段读完最终独立报告的 **279 LF、全部 11 节**，
包括 PML1–PML25 和所有未编号证明的重建、来源接收、角色披露和未支付范围。
我接受该完整报告的 **PASS、零项必改** 结论及其全部范围限制。
主稿没有因本次审查而修改；原始 13 个冻结成员全部保持原样。
这是一份形成作者的实际接受记录，不新增独立定理审查票。

随后我实际读完审查者来源台账全部 **681 LF** 与最终冻结全部 **153 LF**。
报告分两段 1–140、141–279 完整阅读，无截断。
台账 1–350 的显示完整；最初合并输出截断了后半部分的一段，
我随后单独重新显示并实际读完 **351–681**，补全全部遗漏。
最终冻结 1–153 完整阅读。接受不是根据消息摘要、PASS 标签、
子代理挑战摘要或文件名推断而作出。

完成这些实际阅读并重算下列身份后的时钟检查点为
**2026-10-12 17:27:58 UTC**。
这是事后检查点，不声称是读完最后一句或文件写入的精确时刻。

## 2. 精确绑定的最终对象

以下所有对象均为 UTF-8、0 CR；字节数、LF 数、Git blob 与 SHA-256
在实际完整接收之后重新计算。最终报告与原主稿逐字节保持冻结身份。

| 对象 | bytes / LF | Git blob | SHA-256 |
|---|---:|---|---|
| 主稿 `complete-current-deletion-parity-matching-bridge.md` | 26,335 / 636 | `961964ee9bfc5bc272cd55ae3540f11d18ec2bc9` | `1d53cb8847f4783dc4ea123a0e89f6834c99ea36a1e75b3f5ea401da642fde81` |
| 完整独立报告 | 36,212 / 279 | `df6024e3d4b8fa55e5dd505ed1e5a274ead1ed90` | `bfb98809326671e59f4ad222cc851c69473379564b906040d820339b5e7cc353` |
| 审查者来源台账 | 29,153 / 681 | `7181c8361a2a07de9f5b9090ac7899c4f22b715c` | `55d14fb3d0cafcd388b8ba1778965e69ed3fd0615a33cf7eae19434e55f7e567` |
| 审查者最终冻结 | 7,329 / 153 | `455c3530744e77c0edea5138011226f08e7af1c3` | `45a49a0b3e583cb34a7075559e753930b9014f71b0a01a140809f7b66b712b0a` |
| 原作者冻结 `author-freeze.json` | 6,556 / 171 | `d20e131615c26df9b5bda70c272ed3b8a2b1e485` | `301adea0496a7e676ad1da3c2a9f02b57292d4c4469ea9a31fdcb98c6d3e3234` |
| 补充来源接收冻结 | 1,779 / 43 | `8a1d2eb298eeddc3559fec319662067a60d14644` | `e4c271abfadfcfa49d534d32ef1bc098e7fd7abb102337571677e9ee12e55371` |

完整独立报告位于
[`review-complete-current-deletion-parity-matching-bridge.md`](../parity_matching_bridge_independent_review/review-complete-current-deletion-parity-matching-bridge.md)；
审查台账位于
[`source-reading-and-identity-ledger.json`](../parity_matching_bridge_independent_review/source-reading-and-identity-ledger.json)；
最终审查冻结位于
[`final-review-freeze.json`](../parity_matching_bridge_independent_review/final-review-freeze.json)。

这次身份重算共核对 **59 个绑定出现项**，包括原作者冻结的 13 项、
审查冻结的 7 项、审查台账的 36 项以及补充来源接收冻结的 3 项；
全部匹配。出现项不是 59 份互异文稿，也不是 59 次完整语义阅读。
对审查者两份 129-LF 身份核对记录，本次进行了绑定身份检查，
没有冒称对其作新的全文语义阅读。

## 3. 接受报告第 1–5 节：来源、完整删洞与精确匹配

我接受报告对共同形成、独立审查和来源角色的区分。
PML 使用的删图是删去全部碰到固定顶点集 \(C\) 的边，
包括内部边及该次电流恰好为零的边；保留的图是自由诱导删图，
不是把边界有线化或给洞施加自旋条件。

我接受有序触碰的精确分解
\[
\Delta_C(f)=T_C(f)+d_C(f),
\qquad
T_C(f)=2\sum_{x\in C}f_xF_x-V_E(f\mathbf1_C),
\]
以及对称项、对角项和零源、空洞、空存活域等分支的核对。
同一个删图上的完整 source square、所有 \(A\)-odd 簇
（包括源质量为零的奇簇）均保留；最小完全匹配的系数为 2，
反向排序的交换论证及并簇支付的方向正确。

我接受原 FK 边缘与原 HT vacuum 使用相同精确 normalizer 的重建。
先从 Edwards–Sokal 颜色求和得到同一密度，再展开有限删边集上的
vacuum marginal。\(g_A=0\) 与 \(g_A=1\) 的分支均有实际处理。
关联性只用于未条件化的自由 FK 律；没有假设奇偶条件化律继续满足 FKG。
完整 matching cost 的下界依靠单调耦合和完整并簇 source square，
不是以互不相容的逐对连通事件替代它。

关键源遮罩为 \(z_C=f\mathbf1_{C^c}\)，因此
\[
L_{K_C}(z_C)=d_C(f),\qquad
M_C(f)\le d_C(f),\qquad
T_C(f)+M_C(f)\le\Delta_C(f).
\]
我接受报告对这一步的全部重建。
不遮罩源时的恒等式另含删掉顶点的对角平方修正，不能与上式混用。
实际 vacuum 给出 \(A\cap C=\varnothing\) 是补充一致性核对，
并不是替代遮罩恒等式的未付前提。

## 4. 接受报告第 6–8 节：两个极限与原始电流律

我接受固定有限孔洞、每个固定有限 \(\beta>0\)、
非负 \(\ell^1\) 源的自由 FK/HT 体积极限。
有限标记连通划分随自由盒耗尽稳定，完整源尾有统一控制；
原上图 FK 边缘也被单独识别，不能只证明删图下边缘的极限就略去它。
无限簇被允许，有限 \(A\) 与可求和源确保对象有定义。
报告对有限 source truncation 和实际 \(f|_{\Lambda}\) 序列的核对完整。

回到原始电流应用时另要求每个固定 \(\beta_R<\beta_c\)。
我接受两条 factorial currents 的源、计数及精确归一化常数，
原始端点测度
\[
\nu_{R,s}
=\lambda_R^{-1}\sum_yG_{\beta_R}(0,y)\,
\mathbf P_{\beta_R}^{\,\varnothing,\,0\triangle y},
\qquad
\nu_{R,s}(\Omega)=D_\chi=\chi_{\beta_R}/\lambda_R
\]
保持不变；不存在补加的 Gaussian 端点因子。
\(y=0\) 时根仍是物理根，完整根 component 仍被保留。

我接受报告从 EFNR 直接接口核对的 normalizer cancellation、
one-visit switching、固定源局部计数极限、内盒退出界和有限 complete component
集合上的总变差收敛。先得到完整 component 的有限性，再用有限 cut 的
奇偶约束强制两源在同一 component；没有循环假设两源已在同一有限簇。
然后才把固定 \(C\) 的新匹配量传入原始 component 分布并作端点行极限。
这不需要对端点平均的 \(|C|\) 矩作无证的统一估计，
也不构成临界历史律或整个无限计数空间总变差定理。

我接受 Gaussian 平移、反射对称和 \(\cosh\) 配对给出的
\(F_x\ge w_R(x)F_0\)，以及
\[
T_C\ge\max\!\left\{2F_0-1,\ F_0\sum_{x\in C}w_R(x)^2\right\}.
\]
这里是两个可用下界的最大值，不能把二者相加。
这部分在 PML 中自行重证，没有把 GT 当作前提。

## 5. 接受报告第 9 节：原始 inverse-half 的准确方向

保留主稿的 \(C_R,\lambda_R,\beta_R\) 和所有可用实数 \(R\)。
令 \(r_C=\Delta_C/C_R\)、\(a_C=(T_C+M_C)/C_R\)、
\(b_R=(2F_0-1)/C_R\)。我接受
\[
C_R^{-1}\le b_R\le a_C\le r_C\le1
\]
以及原始有限测度下
\[
D_\chi\le J
\le J_{\rm match}
\le J_{\rm touch}
\le D_\chi\sqrt{\frac{C_R}{2F_0-1}}.
\]
此处 \(J=\int r_C^{-1/2}\,d\nu_{R,s}\)；
匹配证书给的是它的上界，不是实际逆量的下界。

我接受联合小值尾 \(H_R(t)=\nu_{R,s}\{a_C\le t\}\) 的事件包含关系，
以及以真实总质量 \(D_\chi\) 为基准项的层析恒等式
\[
J_{\rm match}
=D_\chi+\frac12\int_{b_R}^{1}t^{-3/2}H_R(t)\,dt.
\]
闭阈值的原子、\(b_R=1\) 的退化情形和正函数 Tonelli 已核对。
有限盒 passage 只用可用的根对角下界，不把无限体积
\(2F_0-1\) 下界无根据地提前放进任意有限盒。

## 6. 接受报告第 10–11 节：剩余缺口与审查范围

\(M_C\) 是固定原始 complete component \(C\) 后，对辅助 vacuum 和
新鲜删图 FK 的条件平均。主定理没有声称每一个辅助样本的 matching cost
都不超过实际 surviving-pair loss；两者不能换位。

正的平均 matching mass 不支付 inverse-half 的上界，
因为此处使用 Jensen 所需的方向相反。
本稿未证明尺度有用的联合小值尾 \(H_R\)，未控制 \(D_\chi\)，
也没有证明实际局部磁响应 \(S_{\rm loc}(u)\) 或其积分的上界。
零场 response 与带场 response 必须保持区分。
没有无条件证明 \((\beta_c-\beta)\chi_\beta\) 发散，
也没有借此宣布原始 \(J\) 的实际发散。

我接受第 11 节的完整覆盖表与“零项必改、主稿零修订”处置。
原始三维临界 Ising 问题所要求的非高斯连续场、全尺度分布与矩收敛、
完整共形协变并未由 PML 解决；本 unit 路线中的正 Binder 下界也未得到。
新增的匹配稀释探索是另一个未审查的形成任务；
其未来内容不回写进本次冻结主稿或本次接受的证明。

## 7. 来源接收、完整阅读与命名接口的边界

我保留本人在形成和接收阶段已经完成的九份直接来源全文阅读，
其逐文件的新读、保留读和精确身份见原作者台账；
不把审查者本次新读全部 2,937 LF 自动计作我的新增阅读。
我也保留本人实际完整读取 EFNR 接受 104 LF、原始 LNR 报告 157 LF、
LNR 实际接受 43 LF、其冻结 41 LF、全部 13 URL map 的 87 LF、
提取身份 77 LF，以及本人的来源接收 receipt 151 LF 和冻结 43 LF 的记录。
EFNR/LNR 接受链的补充定位属于真实来源接收补充，不是 PML 数学修订。

四个大归档容器只作结构查看、原成员提取和完整字节身份检查，
不宣称完整语义阅读。LNR 的 13 个 URL 替换已逐条读取，
正向与反向全文字节重建均匹配，所有非 URL 字节保持原样。
原始 LNR 作者接受与允许的可逆链接迁移实际衔接，不凭“已发布”推定接受。

HP/CL/NW/ZCC、one-visit switching 与固定次临界 sharpness
通过已完整读取的 EFNR 主稿、完整独审和真实接受作为明确接口采用；
不宣称本次新审所有祖先原始文件。
FH 完整主稿已读，但其独审和实际接受不是本次新的全文读域；
只使用并重建 FH3–6 的密度、完整损失和实际边缘接口。
PM 的 SP/MH/HC 历史律及其祖先不进入此桥接的假设。
EG 的主稿、独审和真实接受采用各自已披露的实际保留读域，
其触碰结论在 PML 内再次证明。
LNR 的 magnetic upper、MR product 和 quartic error 不是本稿新增前提。

审查者在台账中记录的新读原始 problem 19 LF 及其身份归该审查者所有；
本次不把那次阅读转记为我的新增全文阅读。
同样，子代理的只读挑战不替代主审查者的实际完整阅读，
也不新增第二个 PML 或 peer PM 完整审查票。

## 8. 实际后续关口与操作边界

此文件只记录本形成作者已经完成的报告全文接收与实际接受。
审查者尚需亲自读完本接受全文并重算主稿、最终报告和接受三对象，
再另行写入真实接受核对。该后续核对在本文件写入时不预先记作完成。

不代共同形成者 `/root` 声称新的全文接收、作者接受、采用或发布。
本次只在既有授权的 intake 作者目录新增接受文件；
没有修改冻结主稿、独审、既有来源档案、canonical、导航或其他 unit，
没有远端修改、Forum 行动或数学程序、数值探索、旧 checker。
本接受文件的实际全文自读及最终身份将在随后的独立接受冻结记录中登记。

~~~~

## 完整原始审查者真实核对

~~~~markdown
# PML 实际作者接受核对：最终完整独审的真实闭环

Unit: **Ising 3.3.2**。核对者：**/root/microscopic_response_independent_review**。

## 1. 实际发生的阅读与核对

本核对发生在 PML 最终完整独立报告冻结、形成作者实际全文接收并新增接受文件之后。我已经亲自完整读取作者接受全部 **218 LF / 8 节**，分为连续的 **1–120、121–218**，无截断；同时完整读取作者接受冻结全部 **153 LF**，无截断。不是根据作者通知、PASS 摘要或其他代理的接收代作结论。

随后我重新计算主稿、最终报告、实际接受及其冻结的完整字节身份，并复核下列来源和冻结绑定。完成此次全文阅读和全部身份核对后的实际时钟检查点为 **2026-10-12 17:30:47 UTC**。这是事后检查点，不是最后一句阅读或文件写入的精确时刻。

结论：**最终完整独审 PASS、零项必改；作者已实际接受；本独审者的实际接受核对已经完成。** 主稿及最终报告均保持原冻结字节，作者没有提出数学、来源或范围异议，没有修订主稿。

## 2. 三个精确对象

以下对象均为 UTF-8、0 CR；数字为此次实际重算结果。

| 对象 | bytes / LF | Git blob | SHA-256 |
|---|---:|---|---|
| 主稿 complete-current-deletion-parity-matching-bridge.md | 26,335 / 636 | 961964ee9bfc5bc272cd55ae3540f11d18ec2bc9 | 1d53cb8847f4783dc4ea123a0e89f6834c99ea36a1e75b3f5ea401da642fde81 |
| 最终完整独立报告 | 36,212 / 279 | df6024e3d4b8fa55e5dd505ed1e5a274ead1ed90 | bfb98809326671e59f4ad222cc851c69473379564b906040d820339b5e7cc353 |
| 实际作者接受 | 11,876 / 218 | a2caefdcdf6ce77177d11f8b9ffa936c6db134b8 | 6fdc2f31985debefd4f5b962b6f991598ea22938af0c0e6e933c5811d6dd4017 |

主稿路径为 [complete-current-deletion-parity-matching-bridge.md](../parity_matching_loss_bridge/complete-current-deletion-parity-matching-bridge.md)；完整报告为 [review-complete-current-deletion-parity-matching-bridge.md](review-complete-current-deletion-parity-matching-bridge.md)；作者接受为 [author-acceptance-complete-current-deletion-parity-matching-bridge.md](../parity_matching_loss_bridge/author-acceptance-complete-current-deletion-parity-matching-bridge.md)。

主稿仍与本独审目录最初保存的 26,335 B / 636 LF 原稿副本逐字节相等。最终报告 279 LF / 11 节完整覆盖 PML1–PML25 及每个未编号证明；作者接受绑定的正是这一最终报告。

## 3. 实际作者阅读记录及角色

实际接受者是共同形成作者之一 **/root/successor_intake_audit**。其接受正文和冻结均明确记录：亲自阅读报告全部 279 LF / 11 节，连续 1–140、141–279；亲自读完来源台账 681 LF，后半初次合并显示出现截断后单独完整重读 351–681；亲自读完最终审查冻结 153 LF。其事后阅读及身份核对检查点为 **2026-10-12 17:27:58 UTC**，实际接受文件全文自读检查点为 **17:29:37 UTC**。

这构成形成作者对最终完整独审的实际接收与接受，不增独立审查票。另一共同形成者 **/root** 的新的全文接收、接受、采用或发布未在本次记录中推定。我的 PML 非形成角色、冻结前仅有题名和状态协调接触、既往 MO/GT 独审角色及冻结后只读辅助挑战的范围，均由作者明确接受。辅助挑战不充作第二个完整 PML 或 peer PM 票。

## 4. 数学结论及方向的实际接受

接受逐项覆盖同一有限删图上的完整 source square、所有奇簇包括零源质量簇、最小完全匹配系数与交换证明、原 FK 边缘和原 HT vacuum 的精确共同 normalizer、未条件化 FKG 与单调耦合、真删洞的源遮罩及完整有序触碰分解。

特别核对并接受
\[
L_{K_C}(f\mathbf1_{C^c})=d_C(f),\qquad
0\le M_C(f)\le d_C(f),\qquad
T_C(f)+M_C(f)\le\Delta_C(f).
\]
这里的 \(M_C\) 是固定原始完整 component 后的辅助条件平均；接受没有将平均量改为逐个辅助样本的 matching cost 上界，也没有将未遮罩的对角修正隐去。

固定有限孔洞、每个固定有限 \(\beta>0\)、非负 \(\ell^1\) 源的 FK/HT 极限与固定次临界 \(\beta_R<\beta_c\) 的原始完整电流 component 极限分开接受。两条 factorial currents 的源和归一化、有限 component 的退出控制、局部计数接口、有限 component 集合上的总变差及随后端点行极限均已覆盖；没有把固定参数结果提升为临界一致估计。

接受保留全部可用实数 \(R\)、完整 Gaussian、原始 \(\beta_R,C_R,\lambda_R,\nu_{R,s}\)，实际总质量仍为 \(D_\chi=\chi_{\beta_R}/\lambda_R\)，端点行没有附加 Gaussian 因子。根对角、\(y=0\)、触碰两下界取最大值而非相加、有限盒和无限盒下界的差别均被接受。

作者接受原始逆半次量的方向
\[
D_\chi\le J\le J_{\mathrm{match}}\le J_{\mathrm{touch}}
\le D_\chi\sqrt{\frac{C_R}{2F_0-1}},
\qquad
J_{\mathrm{match}}
=D_\chi+\frac12\int_{b_R}^{1}t^{-3/2}
\nu_{R,s}\!\left\{\frac{T_C+M_C}{C_R}\le t\right\}\,dt .
\]
闭阈值原子、\(b_R=1\)、正函数 Tonelli 及真实总质量基准项完整保留；没有将上界费用、正的平均匹配量或 Jensen 反向使用来证明实际 \(J\) 的下界或发散。

## 5. 来源范围及仍未支付的缺口

作者接受此次来源记录的个人阅读边界：九份直接来源、EFNR 真实接受、LNR 原始完整独审与实际接受及冻结、全部十三个实际 URL 替换和两方向全文字节复原；作者与审查者的个人读取不互相转记。四个大归档容器只有结构、原成员提取及身份核对，没有冒称全文语义阅读。EG 先前亲自完整阅读的保留范围与本次新读区别记录。

HP/CL/NW/ZCC 和固定次临界 sharpness 通过 EFNR 直接主稿、独审及真实接受作为命名接口，未声称新审完全部祖先。FH 完整主稿已读，其独审和真实接受不是本次新增全文读取；所用 FH3–6 接口在报告内重建，不导入其历史或 bypass 结论。PM 的 SP/MH/HC 历史律及祖先不是 PML 前提；GT、LNR magnetic upper、MR product 及 quartic error 也未被加入本稿假设。

尺度有用的联合小值尾、\(D_\chi\) 控制、实际局部带场响应上界、正 Binder 下界、非高斯连续场、全尺度分布与矩收敛及完整共形协变仍未解决。另一匹配稀释探索保持另案未审形成，不回写本次冻结证明。此次接受没有宣称原始三维临界 Ising 问题解决。

## 6. 支持对象的实际身份复核

我此次重新核对原作者冻结的 13 个绑定出现项、最终审查冻结的 7 项、来源台账的 36 项和补充来源接收冻结的 3 项，共 **59 个出现项**，全部相等；另核对实际作者接受冻结中的 **7 个出现项**，全部相等。出现项含重复对象，不是 59 或 66 份互异文稿，也不是新的同次数量的语义阅读。

| 支持对象 | bytes / LF | Git blob | SHA-256 |
|---|---:|---|---|
| source-reading-and-identity-ledger.json | 29,153 / 681 | 7181c8361a2a07de9f5b9090ac7899c4f22b715c | 55d14fb3d0cafcd388b8ba1778965e69ed3fd0615a33cf7eae19434e55f7e567 |
| final-review-freeze.json | 7,329 / 153 | 455c3530744e77c0edea5138011226f08e7af1c3 | 45a49a0b3e583cb34a7075559e753930b9014f71b0a01a140809f7b66b712b0a |
| actual-author-acceptance-freeze.json | 5,901 / 153 | d432f548fecdf432d9badf990dc58f8b6f88679d | 2f3e8d11cab3b8c4e67b2c8fdf10721e15f17d8a68e7c861b36bcb82dfff77ed |

原作者冻结的 13 个对象全未变，主稿、报告、原作者冻结、审查冻结与来源台账均不回写。较早冻结中的 pending 字段保留为当时真实状态；此新文件登记后来实际发生的作者接收及核对。

## 7. 本次操作边界

本次只在 **intake/parity_matching_bridge_independent_review/** 新增本核对记录。没有修改作者接受、原冻结稿、其他 unit、canonical、导航或远端；没有 Forum 行动、数学程序、数值探索或旧 checker。Python 仅用于文本、JSON 和完整字节身份计算。没有读取 AGENTS2。

**完整独审—实际作者接受—独审者真实接受核对的三对象闭环已完成。** Root 的新接收、采用、批次包装与远端发布仍需各自实际发生，本记录不代为登记。此记录随后作全文读回和最终字节身份计算，不在正文预填自己的身份。
~~~~
