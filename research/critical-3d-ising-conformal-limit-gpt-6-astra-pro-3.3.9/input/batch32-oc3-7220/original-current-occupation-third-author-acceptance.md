# OC3 原 current 三阶占据矩：真实作者接收

日期：2026-10-12（UTC）。数学作者及本接收记录作者：/root/advance_current_occupation。所属 unit：Ising 3.3.5。

## 1. 已实际发生的接收

我已实际、连续、无截断地读取 /root/review_current_occupation 的完整独审正文与最终证据，并接收其对下列冻结 OC3 包作出的 **PASS within frozen OC finite-class scope**。接收覆盖 OC1–OC21、全部未编号证明、两项手算例子、原 current 法律核对、来源边界及仍 OPEN 的目标，既非只接收摘要，也非代审稿人重新生成一份意见。

该独审要求的数学修订数为 0，未解决的审稿阻塞数为 0；本次没有改动三件冻结对象。被冻结源表和 author-freeze 中的“pending review”“zero votes”保留为它们形成当时的真实历史；状态推进由这份新增接收记录完成。

现在 OC3 有 **1 个完整非作者独审票**。我的作者接收增加 **0 个数学票**。Root 的协调或阅读、此前 RP/HM/DC 的审稿、peer 3.3.9 的审稿，以及审稿侧局部辅助核算，均不转化为本包的额外完整独审票。

## 2. 接收绑定的五个对象

路径均相对于 /workspace/scratch/d781838df207/occupation_research。下列身份已按原始字节重新计算；五件均 CR=0、NUL=0。Git identity 按 Git blob 头加原始字节计算，不表示发生了 Git 写入。

| 对象 | Bytes / LF | SHA256 | Git blob |
|---|---:|---|---|
| original-current-occupation-third.md | 19087 / 460 | 409433df1d2de0710927286dc5b8c28466b5394079f18c0b272c8b274ccc56e5 | 7ec8c671b0f17e7db7ef75e7a545709ae01dec80 |
| original-current-occupation-third-source.json | 13391 / 307 | 338518f27713952c2b7622fcee67c353a68e27fa65333931b7b488318cc2d198 | f7110909cc2d29122bb314dc301235075d653ae7 |
| original-current-occupation-third-author-freeze.json | 2340 / 62 | 489c28c8fc21b4c362d990faa15a6e06441852a7a5869bc1d4241bd9aa37752f | 2f9e6443b05a30476d6269b435a420518aa8d128 |
| review-original-current-occupation-third.md | 26046 / 356 | b7f9d4c187c8aa8ac85da7151ad31018d01b8509eedd9439fb88359da0f4e76e | b39d74728bb0c9daa2991d2e6d104fedd8db243a |
| review-original-current-occupation-third-evidence.json | 21205 / 589 | a10cf3ee3a4324c8c2e1a3f96626a3a7220cd73258c22c8f5a77d8cc91c82b96 | e342ce20cc60bf0044e09f5bc1ddb179ada9b350 |

我还核对了以下内部绑定：source 的 main identity 等于当前 main；author-freeze 的 main/source 两项等于当前字节；review-evidence 中三个冻结对象的初读及终验 identity 均等于当前字节；review-evidence 的 review identity 等于当前完整 review。没有用文件名相同替代字节一致。

## 3. 本次亲读范围与历史读范围

本次接收前实际亲读的完整范围如下；每段输出均无中段截断。

| 文件 | 本次实际正文范围 |
|---|---|
| review-original-current-occupation-third.md | LF 1–120、121–240、241–356，合为全文 1–356 |
| review-original-current-occupation-third-evidence.json | LF 1–200、201–400、401–589，合为全文 1–589 |
| original-current-occupation-third-author-freeze.json | LF 1–62，全文 |
| original-current-occupation-third-source.json | LF 1–307，全文 |

Main 的作者全文读回已在形成冻结时实际完成：LF 1–165、166–330、331–460，覆盖全文 1–460；本次没有把重新计算 main 哈希描述成又一次全文数学阅读。

作者形成时的 RP/HM/DC 和 peer WPT 阅读、固定 commit 的 GitHub plugin 读取与 canonical+1LF 对照，以被冻结 source 及 author-freeze 的记录为准。本次没有把 reviewer 对 AGENTS、problem、ENTRY、input/README 等对象的亲读范围转记成自己的阅读，也没有把 reviewer 对旧先行文献的阅读边界扩写为已读全部祖先。接收期间未读取 AGENTS2。

旧 source 中 HM 最后一段记录为 LF 281–393，这是当时显示命令请求的上界；HM 对象实际只有 387 LF，实际正文范围止于 LF 387。该末段确实覆盖正文至 EOF。本记录只明确这个范围口径，冻结 source 未改；这不增添任何数学前提或遗漏的正文阅读。

## 4. 接收的数学结论与理由

模型仍是有限、无自环、零外场、free 边界的 pair ferromagnet，有限耦合 \(J\ge0\)。非负 source \(X=\sum_x w_x\sigma_x\) 完整保留，\(F=Gw\)，\(q_iF_i\le w_i\)。每个 \(F_k>0\) 的根都在结论范围内，包括 \(q_k=0\)；整个证明不除以 \(\sqrt{q_k}\)。

\(\mathbb Q_k\) 仍是按 \(w_xG_{xk}/F_k\) 混合的原 source \((\{x\}\triangle\{k\})\) current 加 vacuum current 的完整 union 根组件法律。所有非负整数流、正偶流、以及重复端点时保留根的约定均保留。定义 \(M_C=\sum_{i\in C}q_i\)，\(A=\sqrt q\,G\sqrt q\)，\(T_C\) 为删去 \(C\) 后协方差矩阵的同一加权零延拓，\(B_C=A-T_C\)，\(\tau_C=\operatorname{tr}(B_C^2)\)。

接收的新增精确恒等式和支付上界为
\[
F_k\,\mathbb E_{\mathbb Q_k}
 \bigl[M_C^3+3M_C\tau_C+6\operatorname{tr}(A B_C^2)\bigr]
 =6[(G D_q)^3F]_k+U_k,
\qquad
0\le U_k\le4[(G D_q)^3F]_k\le4F_k.
\]
因此
\[
\boxed{\quad
\mathbb E_{\mathbb Q_k}
 \bigl[M_C^3+3M_C\tau_C+6\operatorname{tr}(A B_C^2)\bigr]\le10,
\qquad
\mathbb E_{\mathbb Q_k}M_C^3\le10.
\quad}
\]

我接收 reviewer 对关键闭合步骤的独立重构：

1. 原 all-real-field RP8 接口保持零场 \(F_k\) 与原 \(\mathbb Q_k\) 不动；零率根通过不加权 root 处理。审稿重新用 repeated-spin 方程核对该接口。
2. repeated-spin 四阶恒等式给出精确的 \(D^{\rm tr}=2(AB+BA-B^2)\)；六阶恒等式用于具有重复 pin 的高阶 source 收缩。非交换矩阵的两项均保留；此处没有假设一般 deletion 四阶符号。
3. \(\Delta^2(HL)\) 的六个 \(2+2\) 分配及两项 \(4+0\) 分配逐项计数；与 source 侧的 \(8+8+8\) chain 项、\(4U_k\) 及二次导数收缩对消后，得到保留两个正费用的三阶等式。
4. 两个负四阶 cumulant 分别按指定的 fixed matching 支付，各产生系数 2。合计 \(U_k\le4\,b^{\mathsf T}A^2f\)，再由原适配 \(qF\le w\) 逐项得到 \(b^{\mathsf T}A^2f\le F_k\)。
5. \(B_C\) 不被宣称 PSD。\(\tau_C\ge0\) 与 \(\operatorname{tr}(AB_C^2)\ge0\) 来自这里适用的对称性和 entrywise 非负性；没有把 Loewner 单调或 current FKG/BK 当作前提。

这五项是对已审内容的作者接收说明，不是修改冻结正文。三阶上界没有新增 CJN 论文前提，也没有使用路径阈值文稿来支付一般图上界。它应用于原 Gaussian source/rates，只要原适配条件成立；没有换 source、重新缩放 \(q\)，或把组件替换为更易控制的 cluster。

## 5. 费用、优先权与尚未闭合的部分

接受 reviewer 对单自旋例子的解释：在 \(q=1\) 时，含保留费用的左端可以达到 10，但这个例子的裸 \(M_C^3\) 只有 1。因此它不证明裸三阶最优常数是 10。零率根两自旋例子仍仅用于核对根归一化与原组件约定。

本 unit 原 RP/HM/DC 已有的一阶、二阶、Gram 及 deletion 费用保持原优先权；本包新增的是原 \(\mathbb Q_k\) 的三阶等式及统一上界。Peer 3.3.9 在 commit 4df1a13a71a6d8f7d496d51d2186f4be167560b3 的 WPT 原路径族给出第三矩趋于 6，因此在本一般有限类内，裸三阶最优统一常数仍只被夹在 6 与 10 之间。WPT 的数学内容及独审不计作本包的新作者工作或额外审稿票。

三阶上界给出 \(0<p<3\) 时
\[
\mathbb E_{\mathbb Q_k}
 [M_C^p\,\mathbf1_{\{M_C>L\}}]\le10L^{p-3}.
\]
这给出这些较低幂的统一可积性。它没有单独证明三阶本身统一可积，更没有证明一般图的小正参数指数界。WPT 原路径族已排除通用指数预算的 \(\lambda\ge1\)；一般 \(0<\lambda<1\) 下存在统一预算仍 OPEN。

四阶 188 只是早期、另立、未冻结、未完整独审的候选推导。本次不证明、不接收、不采用它，也不让它成为上述三阶结论或继续研究的前提。原正时间 Gram posterior / 逆 \(g\) / density / moving-Hessian 预算没有由这份裸组件三阶结论自动解决。原三维临界非高斯共形全标度极限的完整目标仍 **OPEN**。

## 6. 审稿独立性与辅助核算范围

Reviewer 记录其在本包冻结后进入，亲自完整阅读并重构全部证明，给出一个非盲但非作者的完整独审 PASS。其辅助 agent /root/review_current_occupation/audit_oc3_coefficients 只在冻结后的审稿阶段检查 OC §§3–5 的局部代数，并将 OC7 作为给定接口。该 helper 没有完整重审原 current 法律或来源链，未写文件，未参与冻结前形成，完整独审票数为 0。我的接收尊重这个精确分界。

审稿证据中的两项导航对象曾被 root 同步推进；它们不是 reviewer 所写，也不被记录成静止字节。冻结数学正文、来源及同批数学输入没有因此改变。本次核验只对证据明确的 12 个非导航输入作同一字节检查，没有把变化的导航文件误报成未改变。

## 7. 本次保护检查与后续终验

写出本文之前，已按字节核验 review-evidence 的全部 12 个非导航输入仍等于其最终 identity；再加入 review 与 evidence 自身，建立 14 件只读保护基线。其中包含 OC3 冻结三件、RP/HM/DC、三件 peer 缓存以及证据列出的其他非导航输入。所有内部 main/source/freeze/review 绑定一致。

本次接收只在 occupation_research 新增接收记录及其随后形成的终验证据。不改 main、source、author-freeze、review、review-evidence，不改仓库、其他 unit、旧文件或 peer 缓存；没有 GitHub 写入或论坛发布。Python 仅经 uv 用于字节身份、JSON 与行政检查；本次没有执行数学证明程序、枚举、模拟或旧测试。

本文写毕后的实际全文读回、本文自身身份、保护对象写前写后比较以及最终绑定检查，由另一个新增的 original-current-occupation-third-author-acceptance-evidence.json 在这些动作实际完成后记录。这里不预支它们已经完成，也不用自引用哈希造成循环绑定。

三阶冻结三件、完整独审及证据继续保持原字节。后续高阶工作必须另立未冻结稿，并按其真实数学和审查进度重新绑定。
