# SC 续接报告：共享源避交与真空域开关

2026-10-08 UTC。**Ising 3.3.3**。本次自然研究批次已完成有限证明、完整非作者审稿和精确重放。原始三维临界非高斯共形标度极限仍开放。

## 1. 两项采用结果

[共享源电流主稿](../work/shared-current-avoidance-affinity.md)在原同源有序 marks 下，严格区分两源物理避交、共享一条 sourced 色的三流避交和两个独立增广组件避交。三者作为有序不交集合的实际子概率律满足
\[
\nu_3=\sqrt{\nu_2\nu_4}.
\]
它识别了旧平方 partition 修正中间的一次幂。归一化后给出精确 Hellinger affinity；未归一化时给出真实额外相交事件与平方余项
\[
\epsilon_C=\rho-\delta,\qquad
\mathcal D_C=2\rho-A-\delta,
\]
\[
A=\delta+2\epsilon_C-\mathcal D_C
\le\delta+2\epsilon_C-\frac{\epsilon_C^2}{1-\delta}
\quad(\delta<1).
\]
\(\delta=1\) 的零避交分支单独处理。重复物理 marks 不被删除。

[真空域开关主稿](../work/vacuum-domain-switch-and-avoidance-cost.md)进一步证明，给定不交 S,T 与余域 U，
\[
Z_GZ_U-Z_{G\setminus S}Z_{G\setminus T}
\]
是两个明确域上真空 currents 的非负事件和。固定总多重图上的着色双射给出全部 Taylor 系数非负。因而
\[
h(S,T)=1-\frac{Z_{G\setminus S}Z_{G\setminus T}}{Z_GZ_U}
\]
是一个有界真空事件概率。原 native 避交记录后增加两个条件独立的辅助 mixed-vacuum pairs，恰好产生质量 \(\epsilon_C,\mathcal D_C,A-\delta\) 的一次、双次与至少一次事件。

这里的辅助律已完整声明。它没有替换原自然三流实验的逐记录条件概率，也没有支付其平均费用。

## 2. 目前能用于原预测量的界

在保持原图 spin law、正源和独立组件几何的前提下，已付 HP、删除与 DSS 输入给
\[
\delta\le \frac{E_{{\bf Q}_w}\mathscr P_G(C)}V
\le A=\delta+2\epsilon_C-\mathcal D_C.
\]
结合原 SPC8，仅得到保留实际余项的
\[
(1+p)\delta+2p\epsilon_C-p\mathcal D_C
\ge p\kappa_U/4.
\]
本批没有把 \(\epsilon_C\) 或 \(A-\delta\) 控制成 \(O(\delta)\)，也没有把大组件容量下传到 native 或停止核心。原 factor-two 目标没有被换名或宣称解决。

单边 \(e^J=2,w=(1,1)\) 已有
\[
\delta=7/8,\quad \rho=9/10,\quad A=23/25,\quad
\epsilon_C=1/40,\quad\mathcal D_C=1/200.
\]
因此共享 full-component 相交确实严格大于物理 meeting。三角形的不同避交类型还给严格的 affinity 平方 \(289/292\)，说明归一化与未归一化的余项不能混淆。

## 3. 审查与可重放证据

[SC 独立审稿](../work/review-shared-current-avoidance-affinity.md)与[VS 独立审稿](../work/review-vacuum-domain-switch-and-avoidance-cost.md)都完整审查冻结主稿、checker 和报告，并独立执行程序。两份审稿来自同一位非作者，未按两位审稿人计数。

| 检验 | 精确范围 | 文件 |
| --- | --- | --- |
| SC | 五个固定图；完整整数 current 支持/奇偶类；独立 spin 条件预测 | [程序](../code/check_shared_current_avoidance.py)、[报告](shared-current-avoidance-checks.json) |
| VS 事件和 | 四图、144 个有序不交集合对；无次数截断 | [程序](../code/check_vacuum_domain_switch.py)、[报告](vacuum-domain-switch-checks.json) |
| VS 着色 | 三图、1836 个明确有界总多重图记录 | 同上，范围另列 |
| 条件记录边界 | 审稿者单独推导的三角形 \(7/19\ne13/38\) | [程序](../code/check_conditional_record_boundary.py)、[报告](conditional-record-boundary.json) |

一般命题来自完整组件分解和着色双射；有限检验与独立重放提供实现及归一化核对，不是用枚举代替任意图证明。 发布前四处 TeX 控制字节作了明示排版修正；[原始冻结全文](../input/shared-current-avoidance-frozen-manuscripts.json)、canonical 映射及[非作者排版复核](../work/review-shared-current-canonical-typography.md)分别保存，数学审稿仍绑定原对象。

## 4. 来源与并发

[采用审计](../input/shared-current-avoidance-source-audit.md)和[精确清单](../input/shared-current-avoidance-source-manifest.json)保留旧结果归属、v1 来源式号修正、最终冻结、各角色与实际读取深度。旧物理运输、平方比修正、GKS、HP、DSS 和开放 factor-two 问题均不计为本批新结果。

在 TC 实际发布之后，同 unit 已发表第87批 CIC 与第88批 PT。CIC 的正原源核心时钟及初始校准保留，后期有限高度条件继续开放；PT 已支付单条源电流完整正分量的预测上界与固定尺度临界完整源传递，本轮重合推导直接归回已有成果。SC 接在实际远端主线上，使用独立名称，仅插入本 unit 新材料和导航，不覆盖其第86、第87、第88、第89批或 TC。[TC 实际完整读回](../input/continuation-tc-publication-readback.json)随本批保存。

发布前还完整核对了第89批采用审计与 TC 接入，保留其所有文件和新增入口；它没有改 TC 数学正文，也未解决后期高度与同 SQ 的有界正端点分支。

[新 P24 的专门接入](../input/peer-p24-2026-10-08-intake.md)区分普通 query、selected-response 前缀和固定测试边缘；其结果不提供所缺的 residual-source 比值比较，也不作为本批证明前提。

## 5. 下一道数学门槛

目前最直接的未证估计是原 native 避交 law 上的 bounded vacuum obstruction 平均能否由 \(\delta\) 控制。它已有确切概率定义，仍需实际临界几何或新的 source-averaged 比较。

另两项独立进行中的工作是：按固定 marks、free outer boxes、完整 Gaussian 源的原次序传递共同组件与辅助律；核对单条源电流完整正组件能否承接现有容量输入。当前采用仍只覆盖有限 SC/VS，不预先认可这两项后续工作。原始非高斯、固定纯幂、全序列、Schwartz 全混合矩及共形/OS 联合命题均未完成。
