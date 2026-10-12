# BCX：完整审票与实际作者接收的 root 采用

Ising **3.3.9**；2026-10-12 UTC。采用人：本线程 /root（Lacia）。本件新增 **0 张数学审票**。

采用 BCX1–29、全部未编号证明、完整冻结及明确的有界物理环数范围。唯一数学作者为 /root/source_split_review；唯一完整非作者、非盲审者为本线程 /root。作者已实际完整读完最终审票及 delivery，接受全稿，0 异议、0 必改、0 blocker、0 修补。

## 1. 精确闭合对象

全部路径位于 /workspace/scratch/8adc72944d9b/；五件均为 0 CR、0 NUL、有 final LF。

| 对象 | Bytes / LF | SHA256 | Git blob |
|---|---:|---|---|
| bounded-cycle-original-current-linear-exponential-window.md | 24616 / 318 | c6c0036d66bcc80f31f910acd46aab504629055299ebfdfe049d732ac6912e31 | 7425e3bb040930d69d97ebfc7dad6b3cae9b416a |
| bounded-cycle-original-current-linear-exponential-window-author-freeze.json | 37935 / 321 | fd236bd3bd777ecf96d2e013b470b193f3e3c3902a9a0b3a8943956ae9fee83f | 9177aa092978c83ec091bbd05427a23c26b69b40 |
| bounded-cycle-original-current-linear-exponential-window-full-review.md | 12921 / 134 | 68987cbee12b9afb61031db066e9b8055b7c80646b55a8936f31e3c8435265e2 | 9e181621d6758efb2e667cf0acc6f54510ccecbc |
| bounded-cycle-original-current-linear-exponential-window-review-delivery.json | 29873 / 105 | 1b892ffe33ddf88c19da9af73507f57e1758e9d6902d938fd6febbff4daaa169 | ca4eb03d0f7f193dd5f7ea6483b353e37048dff6 |
| bounded-cycle-original-current-linear-exponential-window-author-acceptance.md | 9012 / 79 | 9d5d7fd2e1bd183250d82c4132425833278a0e38f235dc13a85cb92237fcbd22 | ac7e930d31458ba1026a35bcf9dc184b11481e56 |

## 2. 本人的完整阅读、角色与实际接收

作者于22:34:47.060717 UTC完成主稿/冻结完整自读后的77路径守卫。本人先完成自己独立形成的 JVO 作者冻结，末守卫22:37:32.535691 UTC，之后才正式作为 BCX 唯一完整非作者审者开始身份核验及首次打开。BCX 初始核心核验22:38:04.920748 UTC，初始77路径/90描述符守卫22:38:59.576799 UTC，均0 mismatch。

本人完整阅读 main318（1–165、166–318）、freeze321（1–130、131–245、246–321），独立重建全部编号/未编号证明后写一张完整票。本人全文自读最终 review134 与 delivery105（1–55、56–105）；22:42:53.275427 UTC最终82路径守卫0错后才正式交给作者。没有把目录、摘要或若干PASS代替全稿。

作者随后本人核验、单次完整读取 review134 和 delivery105，最迟22:49:12.422850 UTC完成；自己写实际接收79 LF并完整自读，于22:50:36.249233 UTC完成83路径末守卫后正式交付。我在收到该最终交付后，已实际单次完整读完这79 LF，输出 f397e4 无截断。因此本人五个核心完整阅读范围为 **957 LF**。身份检查不等于对输入路径新增语义全文读取。

本人的来源读取依完整 delivery 保留：本次 UR 主稿仅1–135、455–539/539 LF；FCM仅1–160/499；PG仅278–312/689的当前复核。WPT main440/review132/acceptance78/freeze162 的本轮完整812 LF、FLE完整链与先前ALB等实际读取按原记录复用。BCX形成 checkpoint 未打开，仅核身份。未新开外部 primary 论文，不把作者的UR全文或别人的祖先阅读转记为本人。

本人是旧FLE/WPT/DHT审者；作者是若干旧来源作者。本次非盲关系完整披露。作者另任 JVO 审者，而双方新候选都先分别冻结，才进入对方完整审查；没有形成公式、证明步骤或修补互授。BCX接收与JVO审查分开记录，各自一票。

## 3. 采用的完整数学接口

仍为原 finite ferromagnetic zero-field free 图、非负 source/rate、原逐点 qF≤w、完整观测空间 rho≤1。令 H_k 为根所在正耦合连通块，r=|E(H_k)|−|V(H_k)|+1。F_k>0即可使用原 Q_k，允许q_k=0。其他无源块的精确因式分解不删除其原观测或全谱帽。

原两条 current 的奇偶空间各有2^r个元素。给定奇偶并图，强制边保留，双偶边的原条件开边率恰为 theta²；乘原 G_kx 后，源分区函数消去，只余 z_empty^-2≤1。该 Bernoulli 描述是原法的条件分解。收缩强制分量后的 multigraph 保留平行边身份；loops、重复pins和s=1空见证均单列处理。

原 minimal-terminal 见证数由剪非终端叶、压degree-two链和spanning-tree剪回控制；提升后的完整强制分量加双重随机见证边有合法Euler端点。按有身份pin的首次到访顺序切割、loop erase并用原两点函数逐段比较，给每个n≥1
\[
 E_{Q_k}M^n\le
 4^r\binom{2n+3r+2}{r}\,n!
 \frac{[(GQ)^nF]_k}{F_k}
 \le K_r n!\binom{n+r}{r},
 \quad K_0=1,\quad K_r=[4(3r+2)]^r\ (r\ge1).
\]
有序标记和原w_xG_kx/F_k端点混合未改，qF≤w给GQF≤F；无sum q≤1或每个F_i>0的附加假设。

对所有0≤lambda<1，非负部分和的真实单调收敛给
\[
 E_{Q_k}e^{\lambda M}
 \le1+K_r\big[(1-\lambda)^{-r-1}-1\big].
\]
固定r≤r_0后对图大小、耦合、source/rate及允许根一致；固定正幂尾/UI和受q控制的局部混合幂随之成立。旧WPT森林子类说明固定r_0类在lambda≥1不可能有统一bare-Q界；不是每个exact r≥1或Gram/actual阈值的锐性证明。

## 4. 来源信用、未付义务和保存边界

UR、FCM、GL、TP、WPT、FLE、OM/AM59、PG/PT的旧内容及原作者/贡献者信用保持。有限查重不是全库或全球优先权断言。这里新增的是有界物理环数原Q的多标记链及线性指数支付，不重新记旧树结果或有限块结果为首创。

原Pi0的完整根求和、一次g与T0不能由bare-Q自动控制；循环版median删除矩阵/根指标A^aP比较、原GL的归一化及总质量运输均未在BCX支付。一般三维盒子环数增长；常数随r增长是此证明的充分费用，不是实际原预算失败。

一般多环原Q线性指数、一般实际共同输出正时间、带符号moving Hessian/MC9、原固定正第四振幅、固定纯幂全实网格的唯一非高斯共形极限都仍 **OPEN**。本件不把任何目标判为已证或已反驳。

只新写本采用件；已冻五件与所有输入保持原字节。本件写成后才完整自读、作末身份守卫并记录真实时间，不提前签署出版或后继动作。数学全为解析推导；uv Python仅作文本/JSON/路径/字节/hash/时间管理。其他unit、共享文件与AGENTS2正文未改未读。

