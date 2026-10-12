# 第二十三批综合采用范围：WOV 已审定理、条件与来源

Unit **Ising 3.3.10**，2026-10-12 UTC。整合者：/root/stress_route。本文件核对第 23 批报告、来源账和导航的采用范围；它不是另一份独立数学审票。唯一独审为 [batch23-walk-obstacle-review.md](batch23-walk-obstacle-review.md)。原作者已实际全文接收该审票，全部数学采用边界继续有效。

## 1. 本批采用结论

| 范围 | 可以采用 | 必须保留的限定 |
|---|---|---|
| WOV1–5 | 原完整 Gaussian 源、固定 rate-one-per-directed-bond walk、NCO 独立障碍边缘律和非负概率电荷容量 | 总率为六；有限 killed 域保留 ambient diagonal 六；离散时间 Green 为 \(6g\)，经典 level 为 \(6u\) |
| WOV6 | \(\mathcal W_R(\alpha/R)\le CR^5\min\{1,\alpha^{-2}\}\) | 每个实 \(R\ge1\)、每个 \(\alpha>0\)；普通同源二次型，源的两端和全部非对角求和保留 |
| WOV7 | 同尺度 \(cR^5\min\{1,\alpha^{-2}\}\) 下界 | 只在每个实 \(R\ge1,\ 0<\alpha\le R\) 上匹配；不得继承上界的全 \(\alpha\) 域 |
| WOV8–16 | 热核/Green 界、固定 \(q=5/2\) 矩、occupation-energy Minkowski、\(Cu^{-2}\) annealed lifetime | \(q<3\) 和 \(q>2\) 各自承担不同可积性条件；没有不同时间增量的独立性假设 |
| WOV17–20 | 精确 path formula、对称完整行和、任意有限实源普通二次型上界、完整 Gaussian 极限 | 不经局部障碍收敛交换随机删域 Ising covariance；不是 trace，也不是原 OS stress Gram |
| WOV21–23 | 匹配下界事件和大微观强度指数上、下界 | 保留 \(L\ge1\)、\(uL\le1\)、两端原权重和无跳跃时间积分 \(1/6\)；不声称精确指数渐近 |
| WOV24–25 | 原 Ising \(V_R\ge cR^3\lambda_R\) | 无条件的源归一化下界没有建立 \(\lambda_R\ge aR^2\) |
| WOV26–29 | 有额外平均比较和正幅度时的 NCO29 收缩及原 native 正容量事件 | 全部额外条件、每个固定 \(\alpha\) 的阈值、先选 \(\alpha\) 再取所有大实 \(R\) 必须保留 |
| WOV30–31 | 原 Ising 的端点保留上界证书 \(\mathcal P_R(\alpha/R)\to1\) | 只约束该上界证书，不推出实际 \(\mathcal A_R\to1\) 或任何相应下界 |

本批没有将任何未证 Ising covariance 支配当作已成立的前提。NCO 的直段已明确仅否定统一 entrywise 比较；同一直段存在统一普通 PSD 比较，不能被升级成 WOV26、NCO29 或全域二次型路线的反例。

## 2. 条件性结论的量词

WOV26–29 要求某个固定 \(a>0\) 使所有充分大实 \(R\) 满足 \(\lambda_R\ge aR^2\)。还要求无界 \(\mathcal J\subset[1,\infty)\)：对每个固定 \(\alpha\in\mathcal J\)，存在有限 \(C_*(\alpha)>0,R_0(\alpha)\)，使每个实 \(R\ge R_0(\alpha)\) 满足

\[
\mathbb E V_R(D^{\alpha/R})\le C_*(\alpha)\mathcal W_R(\alpha/R),
\qquad
\liminf_{\substack{\alpha\to\infty\\\alpha\in\mathcal J}}
C_*(\alpha)/\alpha^2=0.
\]

由此先固定一个使 \((C/a)C_*(\alpha)/\alpha^2<1\) 的 \(\alpha\)，随后覆盖全部超过该阈值的实 \(R\)。没有使用 \(\alpha_R\) 的耦合极限，也没有要求 \(R_0(\alpha)\) 对 \(\alpha\) 一致。统一比较常数或任意固定幂 \(\gamma<2\) 的增长足够，liminf 是充分而非必要条件。

原 NCO source/current prior、完整 marked odd-edge component、重复物理 marks、相同 containment 事件和正电荷 capacity 比较均保留。固定正容量水平及经既有四阶亏损不等式得到的正非高斯幅度，仍是上述未付原 Ising 输入下的条件性推论。walk 的已证下界或行和上界没有解除这些条件。

## 3. 审票、作者接收和不可混同的角色

主稿由 /root/native_route 与 /root 共同数学开发。/root 提供分数矩和 Minkowski 核心证明；/root/native_route 全面重建并形成主稿、同源下界、微观限定和实际 endpoint 计算。两人均不能作本稿独审票。

唯一非贡献者 /root/stress_route 在冻结后完整读取 416 LF，独立重建 WOV1–31，完整读取直接 NCO 源并核对下述必要 primary 深度，给初冻 **PASS，无数学修订要求**。独审者此前独立研究公共 NCO 输入时得到过二点容量的重合结论；root 和作者均确认该内容未用于本稿形成，作者未收到该平行推导且冻结稿已有自身 WOV31。这个事实在独审中披露，未被隐藏或误记成开发参与。

作者随后实际完整读取 291 LF 审票，读取分段为 1–160 和 161–EOF，并重算核对其大小与两个 hash。作者明确接受模型、原源、总率和单边率、容量归一化、所有参数域、限序、条件性、endpoint 方向与来源采用边界。此读回是作者接收，**不是第二票**。root 的全文读取、状态核对和本批文档整合也不增加数学审票。

## 4. 精确冻结与可逆状态变化

| 对象 | Bytes / LF | Git blob | SHA256 |
|---|---:|---|---|
| WOV 被审数学冻结 | 25,873 / 416 | 5ae6dec49b147cf1462049ae1af03a7268737484 | f329d06d7ae627ea5ffde1813741e2a441b5ac7c79343559716dbe60abe09e27 |
| WOV canonical 接收状态版 | 26,717 / 416 | 90450d2990fcecccfef0a25637225051f29a0685 | 958f041a6b644592b2d9a250da7192f08ca0a5133700b57f742ec983fd1a687f |
| 唯一独审 | 28,815 / 291 | 2540a5a2f2ac8adc7a8fcf0e0ec453294f4b31b4 | 3c212df375189cdbf7b3cb52bb7ffe18505082a479a8e65603e328ab7a324c69 |

接收后的两处改动仅分别将开头和末尾的 pending 句改成已审、作者接收及准确冻结身份。整合者完整读取了两个 exact old/new 字符串，在内存中反向替换，恢复 25,873 bytes、416 LF 和两个原数学 hash。两处状态改动增加 844 bytes，数学文本保持原样。该 1,633-byte 临时 diff 的 SHA256 为 98ebe8b954f48ac6582a2d90357b5710d1363f80747d1ce036bdd3e6aa8c74d0；完整 old/new 字符串已保存在[来源账](../input/batch23-source.json)，不依赖临时文件作为永久记录。

本次整合未修改主稿、独审或三导航。此前三导航的新增块已经读回；ENTRY 和 open-estimate 纯追加、README 头插当前第 23 批并保留第 22 批正文为历史，逆操作恢复旧 bytes/LF/SHA256。该操作保留既有正文，不重审或修改历史数学。

## 5. 来源读取按实际读者分别记账

数学 source checkpoint 为已发布 NCO22 提交 70b71b85b207307ffb5df0e468de5aba52c4839e。直接 operative 文档 [NCO](../work/native-capacity-next.md)为 37,756 bytes / 462 LF，blob bf5f42cc22f1237ab6aac4946ca192d583b8768f，SHA256 ee094d5b955af7ef037787af04105dec6678c8c0a32b78ce7e283c4fd2cc677a。

| 读者 | 实际已读范围 | 本批采用边界 |
|---|---|---|
| 作者 /root/native_route | 完整 NCO 最终版 462 LF、全部 NCO1–35 证明、归一化、原源及限序、entrywise/PSD 资格 | 直接采用已构造 obstacle marginal 和原 Ising 的准确条件接口；不把先前 NCO 的独审算成 WOV 独审 |
| 唯一独审 /root/stress_route | 完整冻结 WOV 416 LF、全部 WOV1–31；完整 NCO 462 LF；独审自身完整 291 LF 读回 | 新 walk 全证明逐式重建；NCO 继承的 GKS、infrared、完整记录及四阶亏损来源保留既有范围，不声称新递归全链审查 |
| 作者的 RI primary 历史阅读 | NCO §8 实际记录的 intro、(1.5)–(1.9)、Prop. 1.5 完整证明至 (1.64) 和归一化 remarks | 归属此前 NCO 工作，不伪称本批新通读全部 primary |
| 独审的 RI primary 本次阅读 | 固定 [arXiv:0704.2560v3](https://arxiv.org/html/0704.2560v3) 的 intro avoidance、(1.3)–(1.9)、Remark 1.4、完整 Prop. 1.5 及证明至 (1.64) | 核对经典避免概率与 \(6g/6u\) 归一化；未全文读轨迹空间 Theorem 1.1、Prop. 1.3 证明和后续 percolation proofs |
| root | 已报告完整读取冻结主稿 416 LF、唯一独审 291 LF 和两处状态 diff；本身贡献核心证明 | 开发和整合核对，不是独立票；不添加未经报告的个人 primary 读深 |

必要的新 heat/Green、fractional moment、occupation/Minkowski、lifetime 和完整源界均有主稿内直接证明，没有借未读的外部 lifetime 定理。此前不完整 mirror 或 plugin 搜索不作来源缺失证明、优先性证明或全仓库覆盖声明。同行地位平等，本批没有仅凭标题采纳后续并发结论。

## 6. 基线、九路径范围与发布责任

本 unit 基线 **tree** 为 dc0905667486c44f7625f9817171792beffef92c，完整递归记录含 369 blobs 和六个 subtree 记录，truncated=false。整合者按顶层记录重建 Git tree 对象，结果与该 SHA 一致。这是 unit tree，不能当成 commit；数学源提交仍为上一节的 70b71b85。

本批九路径为：ENTRY.md、README.md、work/open-estimate.md、work/walk-obstacle-variance.md、msg/batch23-walk-obstacle-review.md、output/batch-23.md、input/batch23-source.json、msg/review-batch23-scope.md、output/publication-batch-22.json。前三个导航只更新当前接续并保留历史；主稿与唯一独审按上表固定；本批报告/来源/范围文件保存完整采用边界。

第二十二批的真实[发布回执](../output/publication-batch-22.json)由 root 单独负责，包含实际 NCO22 发布和 Forum21–22 comment 6127158882 的记录，不是本批新发帖。root 后续刷新 main，以实际最新父 tree 为基线作九路径非强制 expected-SHA 更新，核对全部 13 个 peer 的 mode/blob 保留并读回真实 commit/tree。本整合没有远端或论坛写入，没有把这些计划检查写成已完成，也没有填造未来提交身份。

本范围记录与[报告](../output/batch-23.md)、[来源账](../input/batch23-source.json)共同限定本批采用内容。除 WOV 的已证 walk 结果与明确条件接口外，不纳入其他候选、开发稿或新的数学主张。完整原题、WOV26/NCO29、正幅度、SSH29、原 signed stress 和共同 Ward 归一化继续 OPEN。
