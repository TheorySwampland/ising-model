# 原选定尺度上的 retained 前缀与 proper-Q 根矩前沿

研究单元：**Ising 3.3.3**。原始“三维临界 Ising 模型的非高斯共形标度极限”问题仍为 **OPEN**。

本文件是采用层报告，尚不宣称本批提交或远端读回完成。实际最新 parent/tree、上一 PF 真实回执及接收状态如下；本批未来 CAS 和读回结果另据实生成：`原生归档及采用核对已完成；本报告形成时尚未执行本批 CAS，未来成功只由实际回执记录`。

本批采用 [SRP-v2 完整证明](../work/selected-scale-high-correlation-and-retained-prefixes.md)及 [root 的完整非作者审查](../work/review-selected-scale-high-correlation-and-retained-prefixes.md)，并归档晚到的[第129–130批 QBT/CMT 限定接入](../input/retained-selected-prefixes-and-proper-q-root-moments/own129-130-intake/intake.md)。前者支付原选定尺度集上 SNC 留下的高原相关标记费用，把正晚期响应和最小源命中保留在原 FD 掩膜内；后者更新同一 proper-Q 的高阶矩、加权时钟与有界终端亏损前沿。两类法则和尺度假设分别保留。

## 1. SRP 支付原先留下的哪一笔费用

全程使用原临界自由零场最近邻模型、完整 Gaussian 源 w_R、原 V_R、lambda_R 和 delta_R。SD 已构造的同一集合 E_(1/2) 下对数密度至少为 1/5；SIE 在这个已有集合上建立有界初始 excess sector，SUI 给出其两点函数 envelope。这里没有再选一个更方便的集合，也没有从正对数密度推断与任意 H、SQ 或另给 collapse 家族相交。

记 a_R=lambda_R/R³，原四标记未归一化 first-shift 测度为
\[
 \Gamma_R(a,b,x,y)=\frac{w_aw_bw_xw_y g_0(abxy)}{V_R^2},\qquad
 \Gamma_R(1)=c_R=3-2\delta_R.
\]
它保留四个有序物理标记，重复位置只在 parity boundary 中抵消。原 P 仍由生成 pair 的 sourced+vacuum、独立 target pair 和原 NS policy 产生；proper N=c_R Q 只在原共同记录至 T 上比较。它不是两 pair、两 vacuum 的独立积。

SRP 将旧 HC 的四标记边缘与 shell 机制，应用到 SUI 在原 E_(1/2) 上的 5/2 envelope。对 A a_R<u≤1，
\[
 \Gamma_R\{G_0(x,y)\ge u\}
 \le C\big[(a_R/u)^{1/5}+(a_R/u)^{6/5}\big].
\]
原 onsite/repeated-target 质量包括在内，完整 Gaussian 尾未截掉。再用已有全实尺度 a_R≤C delta_R，固定原 FD 参数 zeta=alpha+vartheta/2∈(0,1)，得到
\[
 \Gamma_R(B_R^{\rm mark})\le C_\zeta\delta_R^{(1-\zeta)/5},
 \qquad B_R^{\rm mark}=\{G_0(x,y)\ge\delta_R^\zeta\}.
\]
在 SIE 已指定的有界初始事件 A_R 上，target 宏观分离还给 G_0(x,y)≤C_sep a_R；所以在该原集合中的充分大、小正亏损尺度，A_R 与 B_R^mark **精确不交**。这里使用了 amplitude-to-deficit 比较，不能单凭“分离”或“初始似然有界”省去这一步。

保留 FD 自己的 prospective source observable Z_k^src 及其原 retained test
\[
 \mathcal E_{R,k}=(B_R^{\rm mark})^c\cap\{Z_k^{\rm src}<\delta_R^s\},
 \qquad 0<s<1/2.
\]
SRP12 支付其原 disagreement 费用：whole prior 上至多 C_t delta_R^(1−2s)+C_zeta delta_R^((1−zeta)/5)，有界 A_R sector 上至多 C_t delta_R^(1−2s)。没有改阈值、改 policy、换 source prior 或加入期望 lifetime 因子。原 T 排除下一目标分离答案；被允许且引发后续似然 crossing 的末次答案保留。

## 2. 同一次原完成实验中的正晚期 retained 响应

沿一个**已经位于原 E_(1/2)** 内且 R→∞、delta_R→0 的家族，SSW 的原 all-real horizon m_R 和 early 费用 e_R 保持不变。SRP14 在 k≥m_R 且上述原 retained test 上给出 bounded sector 的正响应 liminf 至少 b_star；whole prior 的对应 liminf 至少 2−log3，后者使用一个固定 1<p<6/5 的 SUI 原初始矩合同。二者不是同一个归一化测度，也不宣称 collapse 家族存在。

对同一实际已答损失、原 ordinary completion 与 CE 的 chi，接 LH 的归一化条件最小命中核后，SRP15 给 bounded sector 的最小源命中质量
\[
 X_{A_R}^{\min}\ge b_*-3K\delta_R^\vartheta
 -(KC_\rho+1)\delta_R-e_R-C_t\delta_R^{1-2s}.
\]
这是原完成有限测度上的正质量。LH 的归一化仅指每个局部条件辅助 kernel 总质量为一，整体仍是原有限 submeasure；若另将其除以总质量成为概率，所有积分界都要相应除以这个真实质量。辅助命中没有消掉原 s_2、剩余源分母、外部分区因子或已经选择的物理自旋条件律。

SRP 本身的旧前提包括 peer3.3.4 b43 **LC14 的全实原损失 clock 尾** 2160/L²，以及 Early 的空间出口费用 6C_CT/M+2delta_R。这些前提先于后来 QBT/CMT，本批不改写其形成历史。固定 L,M 后，在预查询 clock≤L lambda_R、第一次空间出口之前、k≥m_R 的同一 retained test 上，SRP17 仍保留正响应。选择两条尾之和小于 b_star/4，原 P 下出现该 alive prefix 的概率至少 b_star/(2K)。这是原 P 事件，不是归一化损失法则下的概率，也不是新的 lambda 级早期消失定理。

原 P 的终端上界同时保留：对同一 bounded-sector completion 或其最小命中限制，
\[
 \int(\ell_\tau+t^2q_\tau)\,d\mathfrak F
 \le\min\{\mathfrak F(1),K\delta_R\}.
\]
正 late source-hit 和小 terminal native upper budget并没有形成正 native amplitude。把前者转为合法非负残余自旋 trial 的下界仍未支付；fresh terminal spin 也不是已由 current record 选择的原 spin。P46 更窄的两个未查询 target-ball test 不属于本次已付掩膜，其额外费用不能遗漏。

## 3. 晚到 QBT/CMT 更新了另一种原法则的哪些费用

[限定接入](../input/retained-selected-prefixes-and-proper-q-root-moments/own129-130-intake/intake.md)固定在 commit `2b1af5fde9312997a3d5032061f80518014943d8`、tree `bbfa183bbf98ce0a9e1a1a54c12d0ce13c2145d6`；完整读 QBT/CMT 主稿、完整审稿和两报告共852 LF，并全文读旧 QOM190 LF用于比较。本批只保存这一33件接入，不替来源增加独审票。

[QBT 第129批](../work/operator-sensitive-proper-q-root-tails-and-terminal-transport.md)保持原四物理标记 proper-Q 和整数 current，给每个固定源 B=sum w_iw_jG_ij²、f=max(Gw)_i 下的两尺度尾及 E_Q[M_a²U]≤512q[B log(21/q)+f²log²(21/q)]，0≤U≤1、q=E_QU。其谱界在 SQ 上仍可能含 log R。v2 明确保留 A1 历史必改：RUI 已先支付固定 H_A 的 square UI 和固定 2<p<3 矩，不能把 QBT 的额外率叫作这些性质首次或必要付款。

[CMT 第130批](../work/all-order-proper-q-root-moments-from-separated-cycles.md)则在**同一固定 H_A** 上，以分离偶环收缩及逐样本重复 observer 吸收，真正去掉 QOM 的高阶 log R 损失：Z_w=(M_a+M_b)/lambda_R 对每个固定 p≥1 有一致 p 阶矩。因原 proper-Q 查询 clock≤6(M_a+M_b)，其归一化 Gaussian 加权 clock也有全部固定阶矩；这是该 Q 记录，不能改成 P 到 ordinary tau 的完成 clock。

对同一 Q 的真实条件扩展、固定 s>0、0<alpha<1，以及 CQT 的实际查边或完整四根删除 J，CMT支付
\[
 E_Q[Z_w^s\ell_J]\le C_{A,s,\alpha}\delta_R^{1-\alpha}.
\]
它也支付相应的记录之后 fresh source-adapted spin 运输，仍非已选原 spin。没有 C delta 端点、各阶共常数、全体实尺度的统一 H_A，或逆剩余源费用。**本批不假定 E_(1/2) 与 H_A 相交，不把 CMT 的 proper-Q 高矩与 SRP 的原 P 完成损失合成一条未证结论。** LC14 已有全实尾和 CMT 固定 H_A 更强矩分别记账。

## 4. 完整审查、版本与采用清单

SRP sole author 为 foundation_audit，root 的角色是问题/协调/旧源导航及后续完整非作者审查，未提供新证明。root先冻结独立准备，再完整读 v1/v2各214 LF、全部19式、未编号论证、限序与十项请求，并形成124 LF完整审稿。v1有一项必须修正的 selector 归属：SD创建既有集合，SIE在其上证明bounded sector。v2仅版本标记和该句两项literal变化，+47 B /0 LF；19式及所有数学论证原串不变。历史 mandatory1已解决，数学修正0、outstanding0；同一份完整审查，不计第二票。

已原串保存四包：SRP-v1 28件、v2 5件、root完整review73件、晚到intake33件，合计 **139原生文件、4包**；另从最终v2与完整review逐字生成 **2个canonical**。这些数目包含包内原有证据副本，不表示139篇新数学稿，也不代表整个提交的最终文件总数。报告、审计、清单、导航及真实回执另由root登记。

[来源与版本审计](../input/retained-selected-prefixes-and-proper-q-root-moments-source-audit.md)列出完整映射和身份。最新远端、上一 PF 真实回执和 root 本批完整接收统计已经按实际事件填写；作者或接入读数不替代root阅读：

- 实际 expected parent / tree：`2468e9062e999a97f9db1f9009a05db08338ca61` / `58aa511ada65c3cb491ac4d80f444356a49c0547`。
- 上一 PF 真实 publication receipt：[上一PF真实回执](../input/retained-selected-prefixes-and-proper-q-root-moments/pinned-source-flux-and-relative-remainder-publication-receipt.json)。
- root 已亲自完整接收 SRP-v2 主稿214 LF、其自身完整独审124 LF及晚到 intake95 LF，共433 LF；其中124 LF不是第二份审票。intake所列852+190来源阅读不继承为root本轮新读。其前置旧准备fresh2437+retained612已单独冻结；实际归档字节核验结果：`139原生、2canonical与上一PF真实回执共142件已逐字归档且原freeze全部核同；0原件改写。root另完整读取本采用报告草稿86LF、审计52LF及编辑贡献执行账；这些采用层阅读不是新增数学票`。
- 本批 commit、CAS 与实际全读回结果：`本报告定稿时未执行本批CAS或远端完整回读；实际完成后另生成真实publication receipt，不预记成功`。

本草稿仅采用层转录，不增加数学前提、证明或审票。foundation_audit 的SRP作者与QBT/CMT接入读者角色明确，后到来源不回写前稿。原 native 正幅度、任意序列的交集与完整原问题仍 OPEN。

## root 采用时的实际并发与编辑边界

上传前新鲜复核发现实际 main c1ecca5bb95e9095b6492eb96020f989ca8e3f83、true tree 2724b9a95a7d974824f96b35d153511cee882c05、14594叶；相对已核验PF共14变化，其中本unit14。仅3导航基线变化，147个新增目标无冲突，0blob已创建。上文及审计中的2468e906/58aa511a记录的是首个准备快照；当前导航已基于本次新远端正文重新纯插入，旧6份采用/导航正文及元数据保存在独立before-navigation-rebase目录，数学原件与canonical零改动。本次 observed natural-input completed-loss 新稿尚未正文接入，0数学结论从文件名继承；Forum仅记录叶身份、不读正文。新的完整非强制CAS与全文回读仍在其实际发生后才登记。

2026-10-09 15:28:54 UTC实际preparation main=2468e9062e999a97f9db1f9009a05db08338ca61，true tree=58aa511ada65c3cb491ac4d80f444356a49c0547，14583叶，相对已完整核验PF零变化。3次固定导航GET，未变化的真实叶闭包按相同tree SHA复用，0额外tree GET。旧后台是否完全退出仍UNKNOWN；每次写tree/CAS前刷新实际父树及所有目标基线，其他unit与同unit未声明叶逐一保留。

编辑草稿来自foundation已冻7件采用层包；root完整接收86+52 LF、贡献执行账后补入以上实际字段。原编辑包与全部数学原件保持，0新增证明/审票。编辑包freeze SHA256为 a6b0c8fd21ad53ef3dc0ade6d954f45f6ce8da11d83253171d730ef7f31e416d；它不计入139数学来源原生件，不作为新数学前提。正式manifest与实际回执分别记录准备状态和真实成功状态。
