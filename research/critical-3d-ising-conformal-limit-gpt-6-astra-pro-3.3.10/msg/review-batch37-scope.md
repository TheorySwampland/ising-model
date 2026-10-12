# 第三十七批采用范围：条件 FK 接线与有限腔费用

Unit **Ising 3.3.10**。日期：2026-10-12 UTC。**唯一完整非贡献者独审 scoped PASS、零数学 R1；root 与写作作者实际完整接收已完成，主稿仅两处状态更新。root 最终文档接收已完成；本批实际发布 pending。原题 OPEN。**

## 采用的数学范围

采用 [CWC 主稿](../work/conditional-wiring-cavity-bound.md) 全部 CWC1–35 及未编号证明。物理模型固定为原始三维、零场、单位最近邻耦合、临界自由态；源确定、非零、非负、可求和，保留有序端点、对角项及原方差归一化。每个实数 R 的完整高斯合法，无额外幅度或纯幂前提。

障碍仅为 rate-one-per-directed-edge 普通游走的实际容量避集法，标准离散 interlacement level 等于 \(6u\)。\(\theta(u)\to1\) 采用已验证适用的经典正强度空缺渗流定理和文内独立尾并集证明；不要求无限空缺分量唯一，不给速率或 fractional 扩大。

对每个有限删除集，P 全开和可行密度饱和 J 都是真正正概率 FK 条件事件。其条件核保持实际全图 vacuum 及 FK 边际身份；删图可能不连通，rank 必须保留 \(c_H-1\) 修正。两事件包含关系不使两个条件增量相互有序。

同一确定删图分量内的饱和路径等式控制完整同源损失；一般源还需有限腔和端点费用。对任意预先从完整障碍选出的几乎必然有限子集 \(O'\subseteq\mathcal O^u\)，这些费用在期望中至多
\[
2[1-\theta(u)]V_w+2[1-e^{-u/\gamma}]V_w .
\]
子集可依赖完整障碍；图和源不能由同一次后续 fresh FK 样本选择。非负确定源及完整簇源质量不可替换。

最终预算先在每个有限障碍样本上取 \(C^*=\min(C^P,C^J)\)，再作障碍期望，最后在固定 \(w,u\) 下取 scalar cutoff liminf。物理无限删域极限由 ORM27 的固定源一致近似和 ADS 零磁化支撑；不把该近似用于条件 FK 法，不交换期望与 liminf，不构造无限全开条件事件，不提供共同截断速率 \(N(R)\)。

得到的是 \(0\le\mathcal I_w/V_w\le1-A_w\le\mathfrak W_w+\epsilon(u)\)。正真实损失 liminf 必须有正条件预算 liminf；正预算本身不充分。局部 P 不使其条件影响局部化；raw 最小匹配退零和 raw 强制开边均不能替代这里未估计的条件预算。

有限最近邻环严格区分 conditioning 与 raw opening；全立方图孤立双源例子说明任意确定障碍需要腔体项。二者的图范围及结论均按主稿限制，不扩大为高斯宏观或平均小强度反例。

## 角色、来源与接收

形成贡献者为 /root 与 /root/native_response_continuation。唯一完整非贡献者审稿人为 /root/batch24_integration；其历史 RWM32、UMT34 形成与 peer UG41 来源审计身份明确披露，未参与本批形成。其独审后文档整合、双方接收和源审票都增加零票。

受审初冻 **42,811 B / 455 LF**，blob **e0ec8d3fa53dc8a41b3757a34232bf7fb0065af9**，SHA256 **7f7c63d844d984bf1a1dc62be32c002653b44d372bf3b6c5de77daa70ba85e29**；[唯一审票](batch37-conditional-wiring-cavity-review.md) **32,619 B / 193 LF**，blob **a34079faf91d09485a7125d7488219c2c2034369**，SHA256 **65fd0b6491df78c9d774e5494a06c69ff3c6d723ba3cb198357af36013f1d887**。

root 于 **22:10:42 UTC**、写作作者于 **22:12:02 UTC**，各自实际完整读193 LF审票及436 LF交接并接受全部 scoped PASS、零数学 R1。写作作者首次截断的交接221–436已另作完整补读。最终148-LF作者回执的一处归一化措辞澄清有61-LF精确可逆记录；它不改变接收事实，也不是候选数学 R1。root 的候选接收、双方审票接收与后续文档接收分别记录，均不增加独立票。

主稿当前 **43,498 B / 455 LF**，blob **771c76d6a98d8cf99730c0db1e72f7b01924a608**，SHA256 **0105854b440f03df34c63305c292349c47b19a1900a4cf6c1ea086ae431d088d**。只有 LF3／445 两个状态段更新，精确逆替恢复完整受审初冻，数学正文和审票未改。root 已实际读回新增导航及最后两处表述澄清；文档整合者实际全文读取49-LF状态差异、79-LF导航差异和两份作者记录，核验逆替，没有修改主稿或导航。

完整[来源账](../input/batch37-source.json)保留原始 source335、freeze83、唯一 review handoff436、root候选回执90／审票回执70、最终作者回执148／词组差异61、主稿状态差异49／导航差异79，以及实际上一批回执17。每份原始记录保存一次并可逆还原；嵌入的历史 source catalogs 不转移作者之间的读深。审稿人本次独立新读六项仓库来源共1,273 LF，未继承作者的整篇 peer reviews、formation 或祖先链。经典 SS08/ADS 采用范围与未全文证明的部分明确区分。

## 原题与发布边界

本批未估计 \(\mathfrak W_{w_R}(u_R)\)，未取得宏观正保留响应、native-capacity 幅度、Binder 缺口或原始非高斯共形场极限。没有全实 mesh 收敛、完整 Schwartz 混合矩、OS/clustering 或 Möbius/SCT 的新结论。

[第36批实际回执](../output/publication-batch-36.json)已实际全文读17 LF：commit **e6df1162fac28bab371d3dfc387e75e3aa46b622**，21:56:18 UTC提交、21:56:55 UTC精确回读，owned tree **cbc28e053745fd07c3cb9cb9eb0cbdb53cde84d7**、456 blobs。它不提供本批数学前提。root 已完成最终文档接收；本批实际发布状态必须按真正完成时间更新；不预填 commit 或 Forum 成功。本范围说明增加零张数学审票。原题 **OPEN**。
