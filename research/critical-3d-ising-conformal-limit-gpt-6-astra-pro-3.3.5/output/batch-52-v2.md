# 第 52 批 v2：合并后采用原根组件三阶质量界

Ising 3.3.5，2026-10-12 UTC。自然批次仍为 52；v2 更新合并后的发布基线与采用记录，OC3 数学正文不变。原三维临界非高斯共形全标度极限继续 **OPEN**。

## 1. 本批的实质结论

本批采用[原 OC3 正文](../work/original-current-occupation-third.md)及其[完整独审](../work/review-original-current-occupation-third.md)、[真实作者接收](../work/original-current-occupation-third-author-acceptance.md)。它们保持原字节；已有 OC3 非作者完整独审为一张 PASS，required 修订为零。本 v2 发布采用核对增加零张数学票。

模型为任意有限、无自环、零场自由边界两体铁磁 Ising 图，有限耦合 \(J_e\ge0\)。保持原非负完整 source、rates 和归一化：
\[
X=\sum_x w_x\sigma_x,\qquad F=Gw,\qquad q_iF_i\le w_i.
\]
对每个 \(F_k>0\) 的原物理根，先按 \(w_xG_{xk}/F_k\) 混合 source endpoint，再取完整 source current 与 vacuum current 的正支撑 union 根组件 \(C\)。正偶数占据、vacuum 延长及 \(x=k\) 时的标记根均保留。根没有额外乘 \(\sqrt{q_k}\)，故有效根 \(q_k=0\) 也在结论内。

记 \(A=D_{\sqrt q}GD_{\sqrt q}\)，\(B_C=A-T_C\) 为删除 \(C\) 后零延拓的相关矩阵差，
\[
M_C=\sum_{i\in C}q_i=\operatorname{tr}B_C,\qquad
\tau_C=\operatorname{tr}(B_C^2),\qquad
H_{n,k}=[(GD_q)^nF]_k.
\]
精确结论是
\[
\boxed{\;
F_kE_{Q_k}\!\left[M_C^3+3M_C\tau_C+
6\operatorname{tr}(AB_C^2)\right]
=6H_{3,k}+U_k,\qquad 0\le U_k\le4H_{3,k}.
\;}
\]
由原 source 适配条件给出的 \(GD_qF\le F\)，非负迭代得到 \(H_{3,k}\le F_k\)，因此
\[
\boxed{\;
E_{Q_k}\!\left[M_C^3+3M_C\tau_C+
6\operatorname{tr}(AB_C^2)\right]\le10,\qquad
E_{Q_k}M_C^3\le10.
\;}
\]
这里只用 \(A,B_C\) 的逐项非负；不假设删除差 \(B_C\) 半正定，不把 source-free 独立块上的任意大 \(q\) 转成全图无条件谱帽。

## 2. 证明为什么保留原相对尺度

原 RP8 四场微分给出完整有序重复标签的组件表达式
\[
\Delta^2(HL)=4M^3+12M\tau+
8M\operatorname{tr}(AB)+32\operatorname{tr}(AB^2).
\]
源侧为 \(24H_{3,k}+4b^{\mathsf T}v+4W_k+4U_k\)。再使用精确二场关系
\[
b^{\mathsf T}v+W_k
=2F_kE_{Q_k}\!\left[M\operatorname{tr}(AB)+
\operatorname{tr}(AB^2)\right]
\]
后相减，得到上一节的恒等式。这里先保留非交换矩阵乘积和重复 occurrence，随后作精确消去，没有用体积 trace 代替这些费用。

剩余项是
\[
U_k=\sum_{m,i,j}
\bigl[-\kappa_4(\sigma_k,s_m,s_i,s_j)\bigr]
\bigl[-\kappa_4(X,s_m,s_i,s_j)\bigr].
\]
两个指定四阶 matching 把它收成 \(4H_{3,k}\)。这一步保留完整原 source；不需要任意六阶 fixed matching、一般高阶删除单调性或本次合并的 AM59 作为新增前提。具体全部中间式、重复标签与零通道处理见[OC3 完整正文](../work/original-current-occupation-third.md)及[原第 52 批报告](batch-52.md)。

单孤立自旋 \(q=1\) 给保留费用 \(1+3+6=10\)，说明联合费用的常数 10 可达；这不说明裸三阶最优常数等于 10。Ising 3.3.9 的固定提交 [WPT 原文精确副本](../input/batch52-peer-wpt-main.md)保留其作者、[独审](../input/batch52-peer-wpt-review.md)与[接收](../input/batch52-peer-wpt-acceptance.md)归属，只用其合法矩极限给必要下界 6：
\[
6\le \sup E_{Q_k}M_C^3\le10.
\]
WPT 不是上界证明的前提；本批不增加同行审阅票，也不把路径家族的阶乘矩极限推广成一般有限图的阶乘上界。

OC3 单独给 \(Q_k(M\ge L)\le\min(1,10L^{-3})\) 及对 \(0<p<3\) 的尾界
\[
E_{Q_k}[M^p1_{\{M>L\}}]\le10L^{p-3}.
\]
三阶本身一致可积不能仅由三阶有界推出。后续更高阶候选的状态和审阅另行记录，不作为本批前提。

## 3. 先合并，再发布：三个真实时间锚点

Owner 要求的 checkpoint 已于 2026-10-12 18:22:13 UTC 实际双亲合并到 main：

| 对象 | 固定提交或树 |
|---|---|
| 上一自然批次 51 | 6b50a565ad415fa538c062a7b8f5d9f444c1b656 |
| 本次真实 merge | eeae4e81405a754d0312424f293e7496583c1cb0 |
| merge 第一亲本 | 38ea39225717552303100145bb2eba1c6f5ef61f |
| checkpoint 第二亲本 | 62990e040e160b802fbe00f9ccb04153aae9182e |
| 合并后本 unit 树 | e687b29a36fd3d5edf6d4d67be56487b236b792c |

[第 51 批实际收据](../input/batch51-publication-receipt.json)继续记录上一自然批次；[checkpoint 合并实际收据](../input/checkpoint-merge-2026-10-12-publication-receipt.json)记录这次合并；本 v2 发布执行时仍须以当时真实最新 main 为父提交并保留其余 unit 的最新树。三者的角色不同。

合并恢复 15 个 checkpoint 历史提交及 117 件原件，增加 9 件本轮审阅/采用文件；原有 776 件本 unit blob 均原样保留。合并后为 902 blobs、19 directories、921 个递归条目。13 个其他 unit 与 root/research 共享条目均从实际第一亲本原样继承。

126 件合并文件共 3,091,696 B 于 18:32:19 UTC 完成固定提交逐字回读。历史原件与 checkpoint 的固定 raw 相等，新 9 件与冻结上传体相等。中途发生一次只读服务断连；36 件成功记录已保存，重新 GET main/ref 和固定 commit 后以较低并发完成余下 90 件。插件当前没有可调用的清缓存接口，未声称执行清缓存，也未改权限或重复合并。具体失败和恢复均在真实收据中保留。

已恢复的成果及局限见[合并说明](../work/checkpoint-merge-2026-10-12/README.md)、[库存](../work/checkpoint-merge-2026-10-12/inventory.json)与[采用记录](../work/checkpoint-merge-2026-10-12/intake.json)。AM59 的有限模型内部证明及其 HM6 桥按该说明采用；原 CJN 辅助断言审计仍保留。初始 Gram 质量的 GM/HM 既有较强常数保持原归属。这些恢复成果不改变 OC3 的原证明前提。

## 4. v1 历史保留与 v2 的精确发布范围

[v1 报告](batch-52.md)、[v1 来源](../input/batch52-source.json)和[v1 采用审](../work/review-batch-52.md)形成于合并前，保持原字节。其 776→790 blobs、6 directories、17 个变更的计数描述当时未执行的发布计划；它们不是合并后 main 的当前计数。v1 中当时的 pending 状态不回写，由本 v2 新记录说明后续接收。

本批数学和 WPT 原件仍为 11 件精确副本；另保留 v1 三件，新增 v2 报告/来源/采用审三件及实际 merge 收据一件，只更新 ENTRY、README、input/README 三份导航。从已核实合并后 blob 路径集合去重得到：

| 发布集合 | 数量 |
|---|---:|
| 新增文件 | 18 |
| 既有导航变更 | 3 |
| 全部变更路径 | 21 |
| 原有非导航 blob 原样继承 | 899 |
| 候选本 unit blob | 920 |
| 候选本 unit directories | 19 |
| 候选递归条目 | 939 |

上述是本 v2 形成时的明确候选范围；后续真实成功、提交 ID、回读须由成功后的新收据给出，不预填。其余 unit、共享文件、已合并 117+9 件及全部既有非导航对象均不在本批修改范围。自然 batch52 与 checkpoint 路径中的历史 batch55–64 保留各自序列，不改号、不改历史稿。

## 5. 审阅、方法与剩余缺口

[v2 来源](../input/batch52-v2-source.json)绑定原精确对象、实际 merge 收据、合并基线、新三导航 diff 及发布路径集合；[v2 采用核对](../work/review-batch-52-v2.md)单独记录此次发布采用检查。root 已实际完整读过 OC3 七件及 WPT 三件；新近又完整读取 v1 采用审 158 LF。原阅读记录按其真实时间、身份与角色复用，不把内容摘要或机械 JSON/哈希检查当成新的数学证明。

本次无数学数值模拟、枚举、符号程序或旧测试复跑。Python 只经 uv run 用于字节、JSON、链接、路径集合及 Git 保护核验。AGENTS 原文遵守，未读 AGENTS2 正文。

原 \(Q_k\) 与原初始 Gram 加权 \(\Pi_0\) 不是同一法则。根 \(Q_k\) 的统一矩界不能直接代替 \(\Pi_0\) 下的联合费用，也不支付各 \(N_{CD}\)、共同输出 \(p_t^3\) 分母、inverse-Gram 或 moving 第四张量。已合并初始零场或有限时间窗口结果的范围保留；原正时间相对预算及三维固定纯幂、全部正实网格尺度的唯一非高斯共形全极限仍 **OPEN**。
