# Own125 SSW：固定源窗口与原 NS 初段损失的有界接入

Ising 3.3.3；2026-10-09 UTC。transport_review，只读来源接入，0 新数学审稿票。原问题 OPEN。

## 固定来源与本次结论

本次独立 GET 固定 commit **adb560e9319e3dd451c24187cd8e14757efb0d3d**，实际 commit.tree 为 **b2f5bf945fd63ff03847a0c6a312e7f1be9faea8**。提交时间为 2026-10-09T12:17:57Z。随后从根向下读九个实际完整直接目录树，并逐个重算 Git tree SHA，核实九个文件路径/size/blob。此为选定路径的完整链验证，不声称重新枚举全仓。

实际完整阅读 canonical 主稿 293 LF、完整审稿 119 LF、报告 81 LF，共 **493 LF**；主稿前 4 LF 是行政前缀，原证明为 289 LF。原稿/审稿档案别名不重复加全文阅读数。元数据按下列身份、角色、映射、范围字段读取；上游作者和审者的其他 source 阅读不继承。

在这一范围内，新发表的 SSW 有清楚实质增量：它将一条真正多源 current 的固定源根窗口联合律，转成原四标记有限测度下无条件的固定查询初段 loss 消失。原 H/IP-H 与 deficit-collapse 前提不再用于这个初段结论。它没有支付无界历史、宏观相遇、动态正幅度或晚期响应。以下是已发表主稿及其既有独审的准确来源接入，不是我的新独审认证。

## 原串与规范映射

| 对象 | bytes / LF | 精确 Git blob |
| --- | --- | --- |
| 原冻结 SSW-v1 主稿 | 27507 / 289 | 7dc7db450fe86f75bd933d565a393209ccf49197 |
| 规范主稿 | 28540 / 293 | 3a866099cf62024fb2ce6cdb4cae122b7dd7f97d |
| 完整审稿，规范与档案相同 | 19351 / 119 | 852163661391ed040331ae8a614edca524c2e068 |
| 原作者 source/freeze | 30994 / 794 | 0dad7dffe3626920d6804ef4558597c46febb21d |
| 原审者 source/freeze | 22535 / 549 | 04267ae9e5c11525b6cba970b629f3cc3746a5f5 |
| 报告 | 8370 / 81 | 17f13e10bff0fdfb7d213cf5bad866b9c414a932 |

逐字节核实 canonical main = 1033 bytes / 4 LF 的行政前缀 + 全部 native SSW-v1；逆映射无剩余字节。完整审稿没有新增前缀。全部四份原始对象与 published source-identities 和作者/审者相互绑定相符；所有所取文本 CR=0。

这里只见一个冻结版本 SSW-v1，没有 v1→v2 修订。作者 formation 如实记录冻结前把 finite free graph 改为 finite connected free graph；不能将此说成冻结后数学修正。既有完整审稿 PASS、mandatory0、unresolved0，明确不把 SSW20 作为已证定理。

## 实际法则与已付部分

SSW1 先固定 r,h，让 2r 个物理源两两逃离。左侧是一条源集为全部 2r 个顶点的 current 在各窗口内部边上的完整整数计数；右侧是独立 local single-current IIC 边缘。它不是 r 条独立 pair currents 的叠加，也不是窗口与整个外部的联合律。

证明把局部边 parity 的精确概率写成
\[
 C_F(\eta)\,
 \frac{\langle \sigma_{A\triangle\partial\eta}
       e^{-\beta\sum_{e\in F}\sigma_{e_-}\sigma_{e_+}}\rangle}
      {g(A)}.
\]
原 g(A) 分母保留。固定局部 odd Walsh 展开调用旧 LOC37a；可能带号的系数先在有限项中处理。给定 parity 后共同的逐边 parity-Poisson 计数核是归一化且源无关的，故有限 parity TV 控制提升为完整计数 TV。这里的必要 LOC theorem 与全审不是本次另行全文验证的祖先。

在物理四标记 U=(a,b,x,y) 上，比较
\((\mu_{ab},\mu_\varnothing)\) 与
\((\mu_{ab\triangle xy},\mu_\varnothing)\)，运行相同的名义 NS policy。两边共享第二色的整个窗口联合律；没有让真空的两个窗口独立，更没有把观察后实际剩余第二色源改为真空。

原积分 measure 为
\[
 \pi_R(a,b)=w_aw_bG(a,b)/V_R,\quad
 \Gamma_R=\xi\,\pi_R^{\otimes2},\quad
 \Gamma_R(1)=c_R=3-2\delta_R\le3 .
\]
原 loss 对 Γ 积分，不换成 proper-Q 的归一化 Γ/c_R。物理重标记仍在原 sum 中。SSW13 以三配对上界支付四标记 proximity：
\[
 \Gamma_R(\mathcal S_L^c)
 \le6(2L+1)^3\frac{\sum_z w_R(z)^2}{V_R}
     +12(2L+1)^3V_R^{-1/2}.
\]
两项只需临界 susceptibility 发散即固定 L 消失；现有 SG 还给所列 R 次幂上界。此处没有推出新的临界指数。

旧 FH 的在线 common-kernel 因子 2m、名义 charge 逐条已查边传播的定位、及 absorbing padding 保持原来源。SSW15 的完整付费为
\[
 \mathfrak D_A^R\{k<m\}
 \le12m\epsilon_{m+1}(L)
 +6(2L+1)^3 A_R/V_R
 +12(2L+1)^3/\sqrt{V_R}.
\]
先固定 m,L 取全部实 R→∞，再固定 m 取 L→∞。于是每个固定 m 的原 loss 无条件消失，对初始事件 A 和原允许确定 cap/guard schedule 一致，并保留原来包含的最终 crossing answer。

SSW16 进一步只给**存在一个**全实确定 horizon m_R↑∞、m_R≤√R，且 loss≤1/m_R。没有增长率，不能替入任意 m≈R^a、原全时钟或宏观窗口。

## 完成测度、末次答案与仍未付项

SSW17–19 用原 P 的 answered completion：h_k 是实际原侧 heavy answer 的 L_k−L_{k+1}，其后继续原 P 条件核。任意未来完整记录的 bounded score 先由非负性丢掉，才对可预测的 k<m 使用条件补偿。它没有把未来事件假定为前缀可测，也没有把 common-T proper-Q 似然延到普通 τ 后。

SSW18 中 χ 的辅助 test pair 为 \(\mathbf P_{H_k}^{S_{1,k}\triangle xy,\varnothing}\)。这个附加测试的 vacuum 不等于真实历史 residual second source；它仅作为同一完成测度内的 [0,1] score。因此其 early part 消失，但
\[
 \mathcal H_{\mathcal E_R}(\chi\,1_{\{k\ge m_R\}})=o(1)
\]
正是 SSW20，仍未证。对已有条件成立的 collapse/crossing 正质量，全部质量跑到这个无速率 horizon 之后与新定理相容。

与 CD 的 cap×δ 普通终端方差界、BFA 的 source-sensitive 终端/未来项不是同一个费用。SSW 没有证明 natural FK 与原 NS 共用 Markov kernel，主稿还明确不以自然 FK 可行性为前提。因此不能仅靠固定 local-current product 或新 early-loss 消失支付 NA 局部见证几何、宏观 capture，或把它移入 MI 的四流 augmentation Γ_R（与这里同名的初始有限 measure 有别）。

## 来源与角色的有界接收

本次不新读 LOC672/其全审529、FH366/全审183、SG202/采用审164、P45350/全审313 等祖先正文；主稿与审稿说明其确切作用和原身份，本次仅保留该归属及原 ledger。也不继承其中作者、审者、并发 root 的 primary 阅读或 whole-tree count。需要把 SSW 当新研究的关键前提时，应按具体风险另行读相应祖先，而不是将本 intake 当全链重审。

原作者为并发会话 /root/tgt_independent_review，原完整审者为 /root/review_native_initial_cost；并发 root 在稿冻后接收，来源记录为零 proof contribution、零 extra review vote。本链 transport_review/root/new_unit_intake 的同名缩写不能据此判为同人。原审者先前 CD 作者、QVL/CQT 审者角色也照录，与本稿不是同一新证明贡献。

SSW author 的 source cutoff 是 21277f0b6d197d5035ccc7b6703dc06f89cfd48e/tree2afd7d5cd21a1bdc0c3b0ac397454b30125de32f；我的接入采用实际已发布 adb560e9…，不把旧 prepared publication JSON 的将来时改成已执行回执。实际 commit 及真树已另取；本次不承接另一会话自称的全部发布后 readback。

共 19 次只读 GET：commit1、完整直接目录9、文件9。九个 returned file body 的 UTF8/bytes/LF/SHA256/Git blob 全部自行复核；九个目录的 Git tree hash 与 path chain 全复核。两个自写 uv 元数据执行分别作身份/映射和最终 freeze；0 数学程序、0 received helper、0 外部消息、0 新票、0 repo/remote mutation。

明确跳过 input/forum-capped-terminal-natural-fk-2026-10-09.json、任何 Forum 正文和 AGENTS2 正文。报告及身份字段中看见其链接/回执时间仅为 metadata，不等于读该正文。publication/author-freeze/review-freeze 仅选读本包 reading-scope.json 所列字段；不伪称全 JSON 的语义阅读。旧 own124 acquisition 的一次不必要显示截断仅用于定位工具返回形状，未增加旧稿阅读票或当新来源证据。

