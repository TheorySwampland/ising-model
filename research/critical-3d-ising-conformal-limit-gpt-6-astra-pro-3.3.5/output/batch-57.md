# 第五十七批：零背景单钟的原四阶张量实际传递

日期：2026-10-12 UTC。Unit：**Ising 3.3.5**。本批采用已经完整非作者独审及真实主要作者接收的 SAT 七件，原三维临界非高斯共形全标度极限继续 **OPEN**。

历史 checkpoint batch55–64 已合并为 `eeae4e81405a754d0312424f293e7496583c1cb0`。自然第56批已发布为 `8349ed84188ebcb93e17beaa57fd9a6627b8887b`；[实际收据](../input/batch56-publication-receipt.json)确认19件516375B固定提交raw全部相等。本自然第57批另立报告，不覆盖恢复的历史第57批路径。

本批采用已冻结 SAT 七件的原结论：从零背景只打开一个实际观察钟时，完整原 source 的全有序四阶张量满足全有限时间
\[
\mathcal R_i(t)\le
1+3t^2\bigl(q_i+3\|Ae_i\|_2r_i\bigr)^2
\le1+48\rho^2t^2.
\tag{57-1}
\]
原 SAT 完整非作者独审为 PASS、必须修订 0，主要作者 MM 已实际接收。**本批报告及精确复制新增数学票 0；原 SAT 仅计 RCO 的 1 张完整非作者票。** 一般同步多钟的原 actual 预算及原完整问题仍为 OPEN。

## 1. 七件精确采用包与接收状态

[本批来源与七件精确清单](../input/batch57-source.json) 逐件绑定原路径、入库的 work/ 相对路径、B/LF/SHA-256/Git blob。七件总计 **130795 B / 2013 LF**，只做字节复制，不把原文件中的历史 pending 或零票状态回写成后来的接收状态。

| 原对象 | B / LF | 采用角色 |
|---|---:|---|
| [SAT 正文](../work/single-clock-actual-fourth-transport.md) | 18324 / 408 | MM/root 作者侧的冻结定理与证明 |
| [SAT source](../work/single-clock-actual-fourth-transport-source.json) | 10051 / 219 | 原来源、贡献与使用范围 |
| [SAT author-freeze](../work/single-clock-actual-fourth-transport-author-freeze.json) | 13189 / 140 | 原三件形成时的冻结记录 |
| [RCO 完整独审](../work/review-single-clock-actual-fourth-transport.md) | 17186 / 314 | 真实非作者全文审阅，PASS，必须修订 0 |
| [RCO 审阅证据](../work/review-single-clock-actual-fourth-transport-evidence.json) | 36732 / 477 | 阅读、身份、证明处置与保护记录 |
| [MM 实际作者接收](../work/single-clock-actual-fourth-transport-author-acceptance.md) | 9881 / 113 | 主要作者真实接收该新审稿，PASS |
| [MM 接收证据](../work/single-clock-actual-fourth-transport-author-acceptance-evidence.json) | 25432 / 342 | 接收全文范围、身份及 46 件旧对象保护 |

作者为 MM 与提供已采用精细常数反馈的 root，均为 0 张独审票。RCO 的资格和完整审阅发生在 SAT 三件冻结之后；本稿复用该真实记录，未重新投票。MM 的接收是 MM 自己完成的动作，本稿仅如实采用；RCO 不代表主要作者接收自己的审稿。RP、ALB、MC、AC、MCC、CSH、THS、CNH、OM、PG 的任何历史票均不转移至本批。

## 2. 原模型、完整张量与单钟结论

保持有限图、零场、free 边界、有限非负 pair 耦合的 Ising 模型，以及完整
\[
X=\sum_xw_x\sigma_x,\quad w_x\ge0,\quad
F=Gw,\quad q_x\ge0,\quad qF\le w,\quad
s_x=\sqrt{q_x}\sigma_x,\quad A=\sqrt q\,G\sqrt q .
\]
\(\rho=\|A\|_{\rm op}\) 是原完整观察矩阵的实际范数；SAT 原稿显式全观察域的 \(\rho\le1\) 前提继续保留。source-free 独立块不从 \(qF\le w\) 自动获得谱帽。辅助单钟选择 i 只规定本次输出的位置，不删去其余 source 权重、原 rates、原观察标签或 HS 求和位置。

令 \(a_{kjl}=-\kappa_{4,0}(X,s_k,s_j,s_l)\)、\(T_0=\|a\|_{\rm HS}^2\)、\(r_i=\|a_{\cdot\cdot i}\|_{\rm HS}/\|a\|_{\rm HS}\le1\)。这里三条观察标签全部有序，允许重复，完整 source 位置只展开一次。只在 \(T_0>0\) 定义能量比
\[
\mathcal R_i(t)=
\frac{\mathbb E_{\rm actual}\|\kappa_{4,h_i}(X,s_\cdot,s_\cdot,s_\cdot)\|_{\rm HS}^2}{T_0},
\qquad
h_i=\gamma\sigma_i+\sqrt\gamma Z,\quad \gamma=tq_i.
\]
实际单钟从零背景开始，其他坐标场为零。原两份 integer current、source 混合、完整正占据 union 根组件和原 \(Q_k\) 平均保持不变；重复 source 只抵消 parity，不删除物理根。

原分区平方比值和删除协方差给精确
\[
R_C^2=1-u\chi_C,\qquad H_C=B_C-uK_{C,i},\qquad u=\tanh^2h_i,
\]
以及先取完整组件均值后的张量恒等式
\[
-\kappa_{4,h_i}=a-uT^{(i)}+u^2S^{(i)},\qquad
0\le S^{(i)}\le T^{(i)}\quad\hbox{逐项}.
\tag{57-2}
\]
由此及四项完整 HS 支付，
\[
\|T^{(i)}\|_{\rm HS}
\le\|a\|_{\rm HS}
+3\frac{\|Ae_i\|_2}{q_i}\|a_{\cdot\cdot i}\|_{\rm HS}
\quad(q_i>0).
\]
这里使用 B 的逐项非负，未使用 B 为 PSD；PSD 顺序只施于初始协方差 A。组件均值在平方之前，未换成组件平方均值。既有 ALB26–32 的 fair binary channel 标量界 \(\mathbb E u^2\le3(tq_i)^2\) 支付实际输出平均，给 (57-1)，对所有有限 \(t\ge0\) 有效。[SAT 正文 §2–§7](../work/single-clock-actual-fourth-transport.md) 与 [完整独审](../work/review-single-clock-actual-fourth-transport.md) 保留详细证明。

\(q_i=0\) 时该轴无变化。\(q_i>0,F_i=0\) 时 i 属于与 source 块独立的 source-free 正耦合块，活跃根的 \(\chi_C=B_Ce_i=0\)，故能量比仍为 1。若 \(T_0=0\)，保留未归一化零张量而不定义 \(0/0\)。

## 3. 同一实际输出和一般有偏背景的准确边界

两个原组件共用一次真实输出；原 \(\Pi_0\) 的双和、pair mass 与 moving H 完整保留。SAT 的单轴精确式仍为
\[
pR_C^2R_D^2
=e^{-\gamma(\chi_C+\chi_D)}
\frac{(p_C^0)^2(p_D^0)^2}{p^3}
=p(1-u)^{\chi_C+\chi_D}.
\tag{57-3}
\]
这只是单轴情形的精确简化。原共同 \(p^{-3}\) 结构没有被独立化或删除，一般同步多坐标的实际 \(\Pi_0\) 预算仍未支付。只有原实验本来仅有一个非零观察坐标时，此单钟就是该原实验。

一般固定有限背景中，令 \(\mu=\langle\sigma_i\rangle\)、\(x=(\mu'-\mu)/(1-\mu^2)\)。真实 Bayes 更新有 \(\mathbb E x=0\)，且完整四形式位置给
\[
\kappa_{4,\rm new}=\kappa_{4,h^0}
+xL_i-x^2\mathcal B_{2,i}+2x^3\mathcal B_{3,i}-6x^4\mathcal B_{4,i},
\]
其中 \(L_i\) 为五阶 cumulant 张量；形式分拆数 \(1,7,6,1\) 与系数 \(1,-1,2,-6\) 均保留重复标签。SAT 的标量矩界没有支付这些当前张量相对于原 \(T_0\) 的费用；在固定背景的 \(\gamma=0\) 处，实际平均能量导数为
\[
\|L_i\|_{\rm HS}^2-2\langle\kappa_{4,h^0},\mathcal B_{2,i}\rangle.
\tag{57-4}
\]
其中 \(\|L_i\|_{\rm HS}^2\) 是非负的五阶方差项。零均值只消去一次 cross term，不能去掉这个平方项。

RCO 原独审中手算的单 spin \(X=\sigma,q=w=1,\mu=1/2\) 边界已由 MM 真实复核：旧能量 \(9/64\)，初始导数 **\(927/64\)**，相对当前能量为 \(1+103\gamma+o(\gamma)\)。它否定把零背景 \(1+O(\gamma^2)\) 界在任意有偏 posterior 直接重启；**它不是原零背景同步 actual 目标的反例，也不改变单钟定理。** 这项手算的原归属是 RCO 的 SAT 独审，本报告不新增证明或数学票。[作者接收 §4](../work/single-clock-actual-fourth-transport-author-acceptance.md) 明确记录这一处置。

## 4. 优先权、阅读范围与原问题

ALB26–32 的 fair-channel 标量支付保持既有 ALB 优先权；其原文件为 actual_average_research/actual-magnitude-leaf-bridge.md，精确身份与来源见冻结 SAT source/审阅证据。SAT 新贡献为原 full-source 张量的单钟精确 current/Bayes 传递、完整 HS 支付与一般背景边界。本文没有把 CSH、PG、粗六／八阶切片、MC9、全标记曲率或新的外部定理变成隐藏前提。

**RCO 准备轮**新实际全文读取的是 MM 接收正文 **1–113 LF** 与接收证据 **1–190、191–342 LF**，两件均完整无截断。SAT 原三件及 RCO 审稿两件沿用同一会话中已完成且身份相同的真实全文阅读，不冒称本轮又做一遍：main 1–215、216–408；source 1–219；freeze 1–140；review 最终读回 1–165、166–314；review evidence 最终读回 1–250、251–390、391–477。旧前提的具体读过范围继续以原审阅证据为准。

RCO 准备轮机械核对仅限字节复制、JSON 解析、B/LF/SHA/Git 和链接；未执行数学程序、枚举、模拟或符号软件。MM evidence 的 46 件旧对象保护 manifest 与六个接收对象身份已核一致；这是行政保护，不是对全部旧对象的再次全文阅读或新增数学验证。

原完整目标仍为 **OPEN**：三维临界非高斯共形全标度极限没有在本批闭合；同步多钟 actual \(\Pi_0\) 预算、一般背景高阶张量相对原 \(T_0\) 的支付及新的 scaling passage 均保持原边界。

## 5. 本批采用、真实阅读与发布范围

root 在本连续会话中实际全文读取 SAT 正文408LF、source219LF、freeze140LF、RCO独审314LF、MM作者接收113LF，以及准备稿113LF和manifest300LF；各段均未截断。477LF独审证据与342LF接收证据仅解析必要决定、身份及保护字段，不把程序核验称为完整语义阅读。RCO的准备轮及其旧独审阅读各自归属RCO，不转记root的新阅读。[本批来源](../input/batch57-source.json)保留逐件身份与实际接收证据。

[发布采用核对](../work/review-batch-57.md)只核最终报告、来源、七件副本、导航和路径集合，0新数学票；RCO的SAT完整非作者独审仍为1票，root/MM作者侧为0票。准备稿、数学原件及其中的历史pending均保持原字节，另建最终报告。

本批11新文件与3导航共14变更；own从972 blobs/19目录/991项变为983 blobs/19目录/1002项，969旧非导航blob按原mode/type/SHA继承。其他13unit及根/共享项保留；执行时取最新main并确认本unit起始树仍等于冻结基线，非force更新。实际收据只在更新成功及全部固定raw回读后另立，本报告/source不预填未来提交。

单钟结果给出原模型内一条完整、可检验的实际平均方向；从这条方向推进到同步多钟需要支付一般有偏背景中的当前高阶张量，尤其正的五阶平方项。本批没有用初始全矩、固定标记曲率或形式零均值抵销来代付该项。
