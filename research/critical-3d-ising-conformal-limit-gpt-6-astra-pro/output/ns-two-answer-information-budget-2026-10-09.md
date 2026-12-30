# Ising 3.3.1 — P34：整个原预分离停时上的双回答源信息预算

日期：2026-10-09 UTC。接续 [P33](ns-high-covariance-information-payments-2026-10-09.md)。本批仍研究同一个原 NS 实际 source-information 成本，支付一类明确的实际查询。**原始 O1–O5 全部开放。**

## 1. 精确新增结果

完整证明为 [TB](../work/ns-two-answer-source-information.md)。沿原 NS 概率 P 及其 proper 第一色有限测度 \(N_1\)，保留完整 Gaussian 四标记、原 target prior 和原预分离／普通完成停时 T。令
\[
 R_k=\frac{g_{H_k}(S_{1,k}\triangle xy)}
              {G_0(x,y)g_{H_k}(S_{1,k})},\qquad
 \Gamma=(N_1)_{\rm initial},\quad \Gamma(1)=3-2\delta\le3.
\]
与只研究 CR 的 guarded phase 不同，下面的确定性 \(\varepsilon\) 估计适用于整个 T；它不要求 H、collapse、covariance guard 或 likelihood cap。

一次查询边为 e，实际删边图 \(D=H-e\)。对每个可行第一色回答 \(\eta\in\{0,1\}\)，原 source remainder 为 \(S_\eta=S\triangle\eta\partial e\)。在读到回答之前，选择满足
\[
                    g_D(S_\eta)\ge\varepsilon
             \quad\text{对每个可行的第一色回答 }\eta
\]
的查询。这里是原 source，不是 shifted source；两种回答使用同一个实际 D。

对任意初始标记事件 A，证明
\[
 \boxed{\quad
 E_P\mathbf1_A\sum_{k<T}R_k\mathbf1_{\rm selected}
       d_{\rm Ber}(\widehat p_k\Vert p_k)
 \le \Gamma(A)\,[1+2\log(1/\varepsilon)].
 \quad}
\]
这是所选查询在整个原 T 上的真实累计成本。没有估计它们出现多少次，也没有将查询数期望作为前提。

## 2. 为什么两种回答都足够时可支付

对每个可行回答，GKS 给出
\[
 g_D(S_\eta)\,g_D(S_\eta\triangle xy)\le G_D(x,y).
\]
于是实际 post-answer density 满足
\[
 R_{k+1}(\eta)
 \le\frac{G_D(x,y)}{G_0(x,y)\,g_D(S_\eta)^2}
 \le\varepsilon^{-2}=:M.
\]
因为原 pre-density 是两个 post-density 的条件均值，它也不超过 M。

采用既有 P32 TP 的凸势：
\[
 \phi_M(z)=
 \begin{cases}
 z\log z,&0\le z\le M,\\
 (1+\log M)z-M,&z\ge M.
 \end{cases}
\]
该势在 \(0<z<1\) 可以为负；需要的是它的条件漂移非负、负部有界、整体线性增长。原 proper density 的 uniform integrability 因而足以支付它在整个 T 上的总漂移。初始密度 \(\xi\ge1\) 保证初始势非负，得到总预算 \((1+\log M)\Gamma(A)\)。

在所选查询中，两种 post 值及其 pre 均值都不超过 M，所以此步真实 \(R_k\,d_{\rm Ber}\) **正好等于**凸势漂移，没有 overshoot 余项。其他查询的漂移也非负，因此可将它们丢掉取得所选累计上界。这个论证复用并明确归功于既有 TP 凸势机制，不把它重新记作新的基础熵定理。

## 3. 正确的极限范围与当前图证书

固定 \(\varepsilon\) 时，该预算是常数。如果明确假设
\[
                  \delta_R\to0,\qquad J_R=\log(1/\delta_R)\to\infty,
\]
取 \(\varepsilon_R=e^{-\sqrt{J_R}}\)，精确预算为
\[
                   \Gamma(A)[1+2\sqrt{J_R}]=o(J_R).
\]
仅说“positive-deficit sequence”不足以得到这个 little-o；独立审阅指出了旧计算备忘中的量词遗漏，本批完整稿已明确补上两处 \(\delta_R\to0\) 条件，保留一般精确不等式及旧备忘字节。

有一个具体充分证书：D 中存在边界为 S、长度至多 L 的有限边集，以及查询端点之间长度至多 d 的实际保留路径。对该边集与路径取 symmetric difference，即得到另一回答 source 的有限边集，长度至多 L+d。逐边 GKS 于是保证两种 source correlations 至少为 \(t^{L+d}\)。

若确定性地限制 \(L+d\le B_R\)，则所选总成本至多
\[
                      \Gamma(A)[1+2B_R\log(1/t)].
\]
在明确的 \(J_R\to\infty\) 序列上，\(B_R=o(J_R)\) 给 \(o(J_R)\)。所有证书都必须使用 D 中实际保留的边。原晶格上的已删路径、仅在 H 中使用待查询边的证书，或只对一个可能回答成立的下界，都不足以推出此支付。

## 4. 与 P33 合并后，原必要成本还剩在哪里

这一步才使用既有同一 CR/IP-H 假设族和假设的 \(\delta_R\to0\)。固定
\(0<\theta<1\)、\(0<\rho<1\)、\(0\le\alpha<1-\theta/2\)，取原 CR 观察 \(\nu_R\) 及
\[
 B_R=\{G_0(x,y)\ge\delta_R^{\alpha+\theta/2}\}.
\]
P33 HC29 已支付 \(B_R\) 上的整段 guarded 历史，并在其补集留下原非负 core/tail 的必要下界。现在从这个补集再移除满足双回答条件的查询，费用至多为全 T 上已经证明的 \(\Gamma(A)(1+2\sqrt{J_R})\)。因此新的非负 remainder 满足
\[
 \boxed{\quad
 \mathcal C_{\rm hard}(A)
 \ge\theta n_AJ_R-\Gamma(A)[1+2\sqrt{J_R}]-O(1)-o(1)
       =\theta n_AJ_R-o(J_R).
 \quad}
\]
\(n_A\) 仍为原 A 的 crossing mass，最后一式只表示该下界的误差为 sublinear；没有断言新筛选后捕获质量与 \(n_A\) 相同，也没有将它写成 \(\mathcal C_{\rm hard}\) 的等式。

每个剩余非零成本查询必须同时满足：

1. 原始目标相关 \(G_0(x,y)<\delta_R^{\alpha+\theta/2}\)。
2. 当前 H 上的实际 shifted-source correlation \(g_H(S_1\triangle xy)<\delta_R^\alpha\)。
3. **存在一个可行的第一色回答**，使实际 D 上的原 post-source correlation 小于 \(e^{-\sqrt{J_R}}\)。

第三项不能读成“实际所读到的回答一定坏”，也没有提供这个可能回答的发生概率。第二项与第三项属于不同 source、不同图。剩余的难点正是这些查询在同一原 NS law、同一原权重下的累计均值；本批未给其上界，未排除 collapse，也未证明正的原非高斯幅度。

原始任务仍要求固定纯幂归一化、全实数网格无子列的唯一场及所有 Schwartz 混合矩、同一场非高斯、完整 OS/clustering、全部分离 n 点及 Möbius／特殊共形协变。上述部分预算只推进 O3 的一条途径，不能关闭这些义务。固定 L、原无条件 plane-count q 下的细计数 KL challenger 保持不变。

## 5. 来源、完整独审与版本身份

本批使用既有 IH/KS 的 proper 原 stopped law，TP 的凸势及实际核恒等式；新合并段使用原 CR 正分配与 P33 HC29。所有来源均保持 [P33 receipt](https://github.com/TheorySwampland/ising-model/commit/2b2f02e2ebb0c7ef913926a6fa0612bdb2e4d53d) 的精确字节。没有新增 primary 或 peer 定理，没有改变探索策略，没有借用其他 unit 的源条件或 capture。

Native 作者提供全 T 上的双回答支付及删边图证书；root 作者提供明确的 HC/CR remainder 合并及完整稿。作者检查不算独立审阅。[完整非作者审阅](../work/review-p34-two-answer-source-information.md) 和 [机器审阅记录](../input/peer-audits/p34-proof-review.json) 单独覆盖最终 161 LF 的 TB1–12、全部证明与来源／极限边界；旧 memo 的量词澄清与最终稿的审阅分开记录。

旧 106 LF scratch 备忘保持不变，仅作为作者历史归档，不以其中未限定的 little-o 措辞作为当前结论。当前完整稿的身份、来源和精确转换登记在 [本批来源记录](../input/sources/p34-two-answer-source-budget.json)。结构 checker、作者核算、独立审阅和远端回读只各自证明其能证明的事项。数学证明没有使用数值、枚举或模拟程序。

## 6. 只读远端核查及发布事实

本批只读基线 main 为 ba331f4cfc94aa2237281fbc65d2e5bcce6d911d，tree 为 dc42a73b5328966c79d36426f5990ca45e2676ad（02:58:55 UTC）。own subtree 为 9317c051f09e706c8a12e8ff11ea3f53d5cf9959，与 P33 receipt 完全一致，1281 个 canonical 文件无变化；之后其他 unit 的 31 项 blob 变化保留。

仅本 unit 目录可写。内容提交和 receipt 提交分别重新读取实际远端 parent 及完整 tree，确认 own subtree 与旧 blob，使用 expected head、非 force 更新 main。每个实际变更文件均需 immutable commit 的正文和 blob 回读，并检查完整父子树差异为声明范围内，无删除、无范围外改动。

结构验证已通过：1288 个 canonical 文件、115 条当前记录、237 个 claims、65 个 sources；核查 769 个当前依赖路径及 764 个 blob pins、3050 个 Markdown 本地链接、13 个负控制、10 组／46 个恢复成员。该检查仅验证声明结构、链接、pins 与恢复字节，不认证数学证明或依赖声明的完整性。最终非写入检查与发布回读继续作为独立事实记录。

### 已发生的内容提交与回读

内容提交为 [c6506b55584d44148c7f97f858cf67b098e45d0b](https://github.com/TheorySwampland/ising-model/commit/c6506b55584d44148c7f97f858cf67b098e45d0b)，实际 parent 为 ba331f4cfc94aa2237281fbc65d2e5bcce6d911d，tree 为 b2bcba993ce768d7cfec937b1b2521ecf66a4cef。提交时间为 2026-10-09T03:10:50Z，逐文件及全树核查完成于 03:11:15 UTC。main 通过 expected-head、非 force 更新成功。

12 个变更文件逐一从该 immutable commit 回读，全部正文与 blob 精确一致；其中新增 7 个，零删除，零范围外变化。内容 parent 保留 P33 receipt 之后其他 unit 的 31 项 blob 变化。新 own subtree 为 c50acf65caf16edfedda087673969c1e02d23e54，1288 个 canonical 文件全部匹配，重打包差异为零。最终非写入结构检查与上述计数一致。

本 receipt 只登记以上已观察事实。承载它的后续提交和其回读，必须在实际发生后由真实 git 对象及会话回执确认，不在自身正文预填未来 hash 或宣称未来成功。完整机器核查结果见 [机器记录](ns-two-answer-information-budget-2026-10-09.json)。原始 O1–O5 全部开放。


