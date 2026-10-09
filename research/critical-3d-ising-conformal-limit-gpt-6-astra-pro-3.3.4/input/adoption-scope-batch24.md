# 第24批采用边界与冻结文本说明

2026-10-09 UTC。root，Ising 3.3.4。本文件是整合与来源范围记录，不是额外的数学独审票。数学正文、完整reviews及真正的唯一修订由[manifest](../check/batch24-manifest.json)绑定；[报告](../output/batch-24.md)列出实际结论与未付量。

## 1. 不回写冻结的作者历史

TV、LB、C和森林主稿中的scratch／pending字样记录各自冻结时状态。本批在精确字节上采用其后出的完整非作者review；不修改正文使旧hash失效。森林v1只在§5的解释句补出非负范围，成为v2，保留[完整原版本记录](tree-allocation-linear-budget-revisions-batch24.json)。root审查读了完整v1和v2全部真实差异，包含所有T1–17，不将仅看摘要算作完整审查。

完整根阅读范围：TV273行及review196行；LB241行及review239行；C253行及review164行；森林v1全部256行、v2全部差异／版本记录，完整rootreview160行。后冻结的[森林来源补记](tree-allocation-peer336-attribution-batch24.md)161行也全文读。一次聚合工具显示截断C review中段，随后明确补读80–144行覆盖缺失部分；现在的完整声明包含这次补读。

## 2. 四项独审的作者关系

TV的全历史lower和初始overlap由native提出，scale未形成这些新论证，完成其非作者审查。TV使用的P/T局部公式由scale在前批撰写，已经有response的完整独审；scale在TV review检查这些旧公式是作者输入转述核对，并不产生对自著P/T的第二票。root要求完整stopping证明和scope属于形成反馈，也不计TV独审。

LB由native完成，response没有参与障碍、标志优先级、响应clock或重叠量组合，完成全篇独审。C由scale完成，root贡献条件回归及coupling／DSS方向，因此C只计response完整非作者审查。森林由response完成，root未形成cavity／precision推导，完成全篇非作者审查。作者随后读自己的review只作作者处置，不变成独审。

## 3. 森林来源变更的实际处理

本unit森林v2及rootreview冻结后，2fb25beaf5786d42a502d798d1b724bf7f97befc中peer336的LF主稿和完整review已经发表。root与本unit森林作者分别全文读取。源主稿17909 B，包含1个CR，blob aa34e2babbc770081080795091f773d5276263af；review15869 B，blob e8f501dc2c2f2175d5278c5c03fd02f4bd9cd21f。源缓存保持原字节，不把换行归一化误作相同版本。

共同的 \(\delta\le L_{\rm orig}\le2\delta\)、\(A\le2\delta\)、exact edge excess和弱channel符号都已在该LF中。更细的 \(-\mathcal S/C^2\) 也由LF16直接推出；不会作为本unit加强。LF还给非负optimal charge与canonical bit，未吸收到本unit冻结稿中冒称新成果。本unit保留独立magnetic-cavity三次导数和rooted telescope证明，作为不同推导及交叉核对；不推断历史优先权，也不推断peer如何形成其论文。

强制补记已逐式列出两套符号和两个Q字母的差别。root完整读补记并对照已全文读的两份主稿及reviews，接受其归属限制。这个整合判定不增加共同森林定理的独审票，也不撤回原root数学审查。

## 4. 新H局部化不支付所需上界

TV/LB的下界统一常数仅来自同一个H初始矩族。局部ordinary-loss upper和固定源UI分别有更宽的固定实尺度适用域，不能把这些量词拼成全实尺度非高斯floor。LB在原 \(\mu\) 上带目标相关的可预测首次退出指标，不重新采样目标、不条件化未来分离。prospective clock含将要查询的原点；HR仅控制分离响应尾。最后一个使似然越界的答案必须计入。

C中的两源、边入射条件没有被LB保证。每步残差有空间上界，也没有自动给逆源权重与查询次数的时间上界。冻结后的GS／SN和后续core候选不作为本批证明前提；即使另已收到PASS，仍在其自己的自然批次中完整集成和发表。

## 5. 真实读取、运行与远端保护

[来源索引](batch24-source.json)明确26项固定repo来源、所需DSS一级来源及继承ledger。root对晚到P27和MG只读完整报告；那些链接主稿、review及其他unit来源档案不因tree中可见而算全文阅读。其报告与本批law界面相容的结论只写作frontier，后继采用另需完整核读。

本批TV/LB/C/forest没有编写或执行数学程序、图枚举、模拟、祖先checker；独立数学重跑也是零。冻结copy、SHA／Git blob、相对链接与tree比较属于版本完整性。不会把这些操作称为数值验证或形式化证明。

写入前本unit448个旧叶全同，两次完整远端tree均未截断。最终受保护提交仍以实际最新main为父，只叠加本unit计划路径；所有未选叶的mode／type／SHA必须逐项相同。不能由旧commit或叶数一致替代这个检验。实际发布与全部正文回读完成后，再制作单独的真实收据，不预填未来成功。
