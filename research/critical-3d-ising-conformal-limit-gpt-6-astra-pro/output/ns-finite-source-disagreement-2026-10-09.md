# P36：有限源失配质量及其源相关二阶矩

本批接续 [P35 的保留源信息下界](ns-retained-source-information-2026-10-09.md)，继续研究 unit Ising 3.3.1 的同一原始三维临界 NS 实验。新增结果是：在原来的四个 Gaussian 标记、第一色换源有限测度和 crossing/guard 停止下，可以保留正的**全共同前缀首次失配质量**，并把其原源相关的二阶矩支付到 \(O(\delta_R)\)。进一步得到一个原 \(P\) 下的可预测查询命中概率下界。结果没有给出 active remaining-graph 能量捕获，原始 O1–O5 仍全部开放。

完整非作者独审已通过：冻结的 333 LF 正文、FD1–25（包括 FD14a/b、FD20a/b）、全部未编号证明与 114 LF 作者 ledger 均为 PASS，数学及来源修正为零。作者核查与非作者独审分别记录。

结构验证已通过：1302 个 canonical 文件、117 条当前记录、243 个 claims、65 个 sources；779 个当前依赖路径、774 个 blob pins、3081 个 Markdown 本地链接、13 个负控制、10 组／46 个恢复成员均通过。此检查只验证声明结构、链接、pins 与恢复字节，不认证数学证明或依赖声明的完整性。

### 已发生的内容提交与回读

内容提交为 [132ddac78df231480ceea832c8d95f1e06d462ad](https://github.com/TheorySwampland/ising-model/commit/132ddac78df231480ceea832c8d95f1e06d462ad)，实际 parent 为 b9057f247df0f5710b1020c1c8bf2b73db043c0a，tree 为 f3922666743495f8156eb3515ca8c85f53db8f81。提交时间为 2026-10-09T03:51:47Z，完整回读完成于 2026-10-09 03:52:22 UTC。main 通过 expected-head、非 force 更新成功。

12 个变更文件均逐一从该 immutable commit 回读，正文与 blob 全部精确一致；新增 7 个，零删除，零范围外变化。完整父子 tree 核查包括每个条目的 SHA、type 和 mode；除了本 unit 及必要祖先 tree 外，其他条目不变。内容 parent 保留 P35 receipt 之后其他 unit 的 197 项文件变化。

新 own subtree 为 701ff6344878d5b03e67dddc94c5a4435c5bcc00，1302 个 canonical 文件与该提交匹配，重打包差异为零；最终非写入结构检查通过。本 receipt 只登记以上已观察事实，其承载提交和之后的回读须待真实发生后另行确认，不在正文预填未来 hash 或成功。全部记录见[机器回执](ns-finite-source-disagreement-2026-10-09.json)。原始 O1–O5 全部开放。


开始本批写入前，只读核对了实际远端 main [21b35719a4f99dc453e73a9f04e88e6cba3affb5](https://github.com/TheorySwampland/ising-model/commit/21b35719a4f99dc453e73a9f04e88e6cba3affb5)，本 unit 的 1295 个 canonical 文件与 P35 回执完全一致；截至该次核对，其他 unit 的 188 项文件变化均保留。没有假定旧会话另有未发布成果。正式提交仍以届时最新实际 parent 为基准。

完整证明为 [ns-common-prefix-source-disagreement.md](../work/ns-common-prefix-source-disagreement.md)；独立审阅为 [review-p36-common-prefix-source-disagreement.md](../work/review-p36-common-prefix-source-disagreement.md) 与 [p36-proof-review.json](../input/peer-audits/p36-proof-review.json)。最终报告文件名为 ns-finite-source-disagreement-2026-10-09.md，配套记录为 ns-finite-source-disagreement-2026-10-09.json。以下结论精确对应冻结 FD333；完整审阅已实际完成，尚未发生的发布结果不预填。

## 同一原始记录上的有限比较测度

仍记原 NS 律为 \(P\)，proper 第一色换源有限测度为 \(N_1\)，其总质量为 \(c=3-2\delta\le3\)。保留初始四标记 \(U\)，令 \(\xi=R_0\)、\(d\Gamma=\xi\,dP_U\)，其中 \(R_k\) 是此前 IH/KS 已证明为 proper 密度的实际源比值。停止 \(\nu\) 沿用 CR：首次 \(R>\Lambda\)、原完成或 prospective covariance guard；查询、源与标记均不改变。初始事件 \(A\) 上的原 crossing 质量记为 \(n_A=N_1(C\cap A)\)，且 \(P(C\cap A)\le c/\Lambda\)。

本批只为比较两条条件记录律而引入辅助共同核：每一步取原答案核 \(p_k\) 与第一色换源核 \(q_k\) 的逐答案最小值。其 alive 密度满足

\[
L_0=\mathbf1_A\xi,\qquad
0\le L_k\le\mathbf1_A\min\{\xi,R_k\}.
\]

这不是新的物理 current 律。由固定可积初始变量 \(\xi\) 支配，\(L\) 自身一致可积；既有 proper 临界记录的有限终止排除了无限记录上的逃逸质量。终端共同测度 \(K_{\rm all}\) 同时满足

\[
K_{\rm all}\le N_1|_A,\qquad
K_{\rm all}\le\mathbf1_A\xi P.
\]

后一项是初始标记加权的原记录测度，并非 \(P\) 本身。alive 前缀后来仍可损失质量，不能误认作终端存活测度的边缘。全共同核的含义是：只有此前两条记录的答案全部一致，才继续保留该共同前缀；第一次答案失配时，把对应质量记在当时的回答前记录上。因此每条辅助比较记录至多贡献一次首次失配，有限质量上界不依赖记录长短。

令 \(v_k=\mathrm{TV}(p_k,q_k)\)。首次失配记录上的有限测度为

\[
\mathfrak D_A(F)=E_P\sum_{k<\nu}L_kv_k\mathbf1_F,
\qquad
\mathfrak D_A(1)=\Gamma(A)-K_{\rm all}(1)\le\Gamma(A)\le3.
\]

同一原 IP-H 族给出初始 \(\|\xi\|_p\le B_p\)，其中固定 \(1<p<2\)、\(r_p=1-1/p\)。Hölder 与稀有 crossing 事件直接推出

\[
\mathfrak D_A(1)\ge
n_A-B_pc^{r_p}\Lambda^{-r_p}.
\]

这里没有反用 Pinsker，也没有由 KL 大推断 TV 大。有限质量来自逐步全共同核以及终端两种支配关系。下界保留的是原 crossing 质量 \(n_A\)；没有把残留记录重新归一化为概率，也没有把未来是否 crossing 提前放入查询信息。

## 源相关二阶矩与保留阈值

对实际查询 \(e_k\)，令

\[
Z_k=\max_{\eta\ {\rm feasible}}
 g_{H_k-e_k}(S_{1,k}\triangle\eta\partial e_k).
\]

\(Z_k\) 是两种可行 prospective 原源关联的最大值，不是 likelihood。SD 的任意源 determinant 界与查询前源关联的直接下界给出

\[
R_kv_kZ_k^2\le C_t\Delta\kappa_k,
\qquad C_t=(1+t)^2/t^2.
\]

因此利用 \(L_k\le R_k\) 和同一原 covariance-loss telescope，得到真实有限均值

\[
\int Z^2\,d\mathfrak D_A\le C_t l\le C_t\delta.
\]

这里逐步支付的是原有相对协方差下降，强制回答的局部失配为零；不需要平均查询次数或后验源数矩。任意初始事件 \(B\) 上，失配总质量至多为 \(\Gamma(A\cap B)\)，所以可直接使用 HC 的初始 high-\(G\) 质量界剔除该标记区域；没有把 HC 的 KL 界转换成时间占用界。

具体取 \(\Lambda_R=\delta_R^{-\theta}\)、\(0<\theta<1\)，以及
\(B_R=\{G_0(x,y)\ge\delta_R^{\alpha+\theta/2}\}\)，其中 \(0\le\alpha<1-\theta/2\)。在同一 H/IP-H 族且明确假设 \(\delta_R\to0\) 时，低 \(G_0\)、两支源关联均小于 \(\varepsilon_R\) 的失配质量至少为

\[
n_A-C_t\delta_R/\varepsilon_R^2
-B_pc^{r_p}\delta_R^{\theta r_p}
-C_H\delta_R^{1-\alpha-\theta/2}.
\]

因此固定 \(0<s<1/2\) 并取 \(\varepsilon_R=\delta_R^s\)，保留 \(n_A-o(1)\)。取固定 \(K\sqrt{\delta_R}\) 时，只能得到 \(n_A-C_t/K^2-o(1)\)：固定 \(K\) 的损失不可删除。若 \(n_A\) 有正下界，可以先选足够大的固定 \(K\) 保留正质量。取 \(K_R\to\infty\)、\(K_R\sqrt{\delta_R}\le1\) 则保留 \(n_A-o(1)\)；若希望阈值自身趋零，还须 \(K_R\sqrt{\delta_R}\to0\)。这是有限质量结论，不需要 P35 为熵误差设置的额外 \(\delta_R\varepsilon_R^{-2}\log(1/\delta_R)\to0\) 条件。

这些参数结论并不新建 Gaussian collapse 序列，而是在此前假定的同一族上说明必要残留位置。残留中的实际原源、换源以及删除查询边后的两种原源仍按各自图与边界定义，不能彼此替换；源关联小也没有直接给出原 current 支撑、空间分离或剩余能量。

## 原 \(P\) 命中概率及未解决部分

令 \(\sigma_R\) 为原记录首次在 \(k<\nu_R\) 命中上述 low-\(G_0\)、两支弱源查询区域的时间。测试由回答前信息决定，故是合法停止时间。每个落入该区域的首次失配，都必须先通过其首个共同命中前缀；从该前缀起的未来总失配质量不超过其 alive 质量。若该区域的失配质量为 \(m_R\)，则

\[
m_R\le E_P[L_{\sigma_R};\sigma_R<\nu_R]
\le B_pP(A\cap\{\sigma_R<\nu_R\})^{r_p}.
\]

特别地，若 \(m_R\ge n_0/2>0\)，原 \(P\) 命中概率至少为 \((n_0/(2B_p))^{p/(p-1)}\)。命中可发生在时间零；这里没有证明 late hitting，也没有确定被命中的 native component、空间位置、保留能量或容量。它是从有限失配质量推出的真实原律事件下界，不能代替原目标所需的 active 捕获。

P35 的 SD 给出原始 \(R_k\)-加权 KL 的对数下界，本批给出有限 \(L_k\)-加权首次失配质量及其 \(Z^2\) 矩。两者都是已证明量，但不是同一个预算。由于 \(L_k\) 可以远小于 \(R_k\)，不能用 \(\mathfrak D_A(1)\le3\) 控制原始 \(E_P\sum R_kv_k\)，也不能把辅助失配质量直接叫作原 \(P\) 概率、旧成功响应律或 active \((D,H)\) 捕获。

有限前缀恒等式在同一 critical proper 记录上构造；阈值直接取实际临界源关联，不通过弱收敛搬运不连续指示函数。全 Gaussian 标记沿用固定截断、外盒极限、固定实尺度再去截断的既有限序。构造本身不假设平均寿命；H 条件只在初始 Hölder 和 high-\(\Gamma\) 质量剔除处调用，没有偷偷升级为晚时剩余图的统一关联界。

本批来源限于已读的 IH、KS、CR、HC 与冻结 SD。共同核机制、有限质量下界、统一二阶矩和原 \(P\) hitting 推论由 root 提出，native 作为共同作者完成完整重构、停止信息与临界终止处理及写稿；独立审阅与作者核查分开记录。不新增研究路线或外部 primary，不宣称文献首创。下一缺口仍是把这份有限源失配质量连接到可支付的实际临界预算或原 active energy capture；完整 O1–O5 与固定 \(L\) 原 plane entropy challenger 均未关闭。
