# CHU 作者对完整独立审查的全文接收

2026-10-12 UTC。Unit：Ising 3.3.5。接收者与 CHU 作者：/root（Lacia）。这是一份独立的新接收文件，不更改已冻结的正文、当前及历史来源、冻结或审查。原目标保持 **OPEN**。

## 1. 实际接收对象

已亲自完整阅读 review_source_defect 保存的审查，实际显示范围为 1–130 与 131–235，覆盖全部 218 LF；未发生这两次显示的输出截断。作者接收不是一张新的独立数学票。

| 对象 | Bytes / LF | SHA-256 | Git blob |
|---|---:|---|---|
| CHU-author-v1 正文 | 12779 / 156 | ee0e5436095096151aaacb8c2c628886660f33aa2bb345a3550ac822ed01c455 | 7b86bad6a3e9f81259296abd23afc89583b0c770 |
| 当前 source-v2 | 10706 / 167 | 369f30d166ebab888c11f110c41e3060b0aac8bdced2de4735fee8b6103564a2 | 71a76486211d1202df6f0bc3b971f112e3430d48 |
| 当前 freeze-v2 | 7688 / 137 | c9e4d7070a1e3a8c104887a5570865d48b08cc6b6f78e9ef1d190737a37448bd | 579df8c43c235d2be3a8eb4ce569da7035a9bbb9 |
| 完整非作者审查 | 24409 / 218 | 42965bf88e7fc66e2a19a352be8e1a6e01bc889bcfb7e40bd3da6762425836b3 | b262d7761507c6a1605d7829058895b9fbe16779 |

上述文件均在同一 cyclic_hub_compatibility_research 目录，分别名为 cyclic-hub-original-energy-compatibility.md、cyclic-hub-original-energy-compatibility-source-v2.json、cyclic-hub-original-energy-compatibility-author-freeze-v2.json、review-cyclic-hub-original-energy-compatibility.md。主文仍为 author-v1，来源修订不称数学 v2。

审阅者给出完整 PASS，没有必须修订项。作者接收全部 CHU1–CHU8、所有未编号论证、每条量词、依赖和来源／历史边界，未只接收主不等式或最终裁定段。

## 2. 接收的数学范围

1. CHD 的全部 \(N+3\) 个原物理顶点保持全源 \(w_i=1\)，原 \(q_N=6/(3N+14)\) 由精确最大行和得到；所有物理顶点观测，\(q_NF_i\le1\) 未改。\(0\le a_i\le1\) 是确定的观测量系数，不得依赖实际输出，也不重调原速率。
2. 原实际 \(O_t=t s+B_t\) 产生同一个字段 \(h_i=\sqrt{q_N}O_i\)。\(\|s\|^2=q_N(N+3)\) 为确定量，posterior 确为原 Ising 场倾斜；Brownian bridge 与 \((\sigma,O_t)\) 独立给出完整有限记录的 endpoint 充分性。这里不产生新的无限体积或 fixed-R passage。
3. 原图是唯一三角 cycle 加普通桥的 cactus，全部顶点保留、唯一 cycle 恰有三个 ports，来源投影恒等。CA1–CA4 的前提及实际张量逐项满足，CA5 一次应用给出每个有限 \(N\ge2\)、每个有限 \(t\ge0\) 的
\[
E_{P_{N,t}}\sum_{i,j,k}|\kappa_{4,h(t)}(X_a,s_i,s_j,s_k)|^2
\le(1+6\sqrt t)^2T_{0,N}.
\]
有序与重复指标全部保留；后三槽的缩放平方恰为 \(q_N^3\)。\(t=0\) 单独取零场，不调用 \(O_t/\sqrt t\)。没有把 CA 的后续响应条件加到该定量接口上。
4. 保留原单个对角项即 \(T_{0,N}\ge4q_N>0\)；原方差 \(V_N\ge N+3>0\)。归一化用原全源的同一 \(6V_N\)，不换成从属来源、潜在来源或删域方差。固定有限时间的系数统一于 \(N,a\)，不宣告同时统一于 \(t\to\infty\)。
5. 星形三边传输率 \(\sqrt{2/3}\)、零源零率中心给出完整物理先验恒等式。三角的八个物理构型权重完整一致，且未归一化权重只差正常数，故接上原叶子和任意实物理场后仍一致。同自旋和同噪声保持完整原实际记录、源、方差和所有物理 posterior cumulants。
6. 删除原物理 0 后，原补图在 1–2 的相关为 \(1/2\)，增广补图保留中心时为 \(2/3\)。原加权删除标记的 (1,2) 项是 \(q_N/6\)，增广的该项为零。两张归一化 complement MGF 除以共同 full MGF 的差恰为 CHU8，系数 \(1/6\)，异号 \(h_1,h_2\) 时为负。零观测速率不等于删除潜在中心的相互作用。
7. 这些等式只排除朴素地将两种 deletion operation、marks 和 likelihood 识别为同一对象；未逐原子计算两个完整 Gram law，也未声称任一完整平均必定不同。原 current／Gram 的一般可转移性依然未证。
8. CHD 同一固定 pair 的质量／score 障碍、原 atom 指数小权重，与 CHU 整个原实际张量的统一上界同时成立。没有由 tensor 上界反推 MC9、固定标记的似然质量导数符号或 moving/fixed Hessian 比较。

## 3. 完整来源与版本历史

作者已完整阅读 canonical CA 正文 413 LF 及其既有完整独审 278 LF；实际 TP 正文新读仅为 1–100 LF，TP 独审新核下载身份而未新读正文。CA5 及其 TP5 定量祖先继续按既有链条继承。作者是旧 TP 作者和 CA 共同作者，以上读取与应用都不构成新 CA/TP 独立票。

作者已完整阅读 CHD 的 556-LF 正文、119-LF 来源、64-LF 冻结、290-LF 完整独审和 62-LF 作者接收。CHD 独审是该候选自身已有的完整票；其精确复用不替 CHU 投票。当前这张 CHU 票则由未参与本候选提议、推导或写作的 review_source_defect 新完成。

作者接受审查对完整历史的核定：初始来源的正文 readback 描述为 1–180；实际命令显示 1–230，正文 156 LF，已全文覆盖。新 source-v2／freeze-v2 只修正这条记录，正文 12779 B 不变。旧 source、旧 freeze 和 38-LF diff 全部原样保存，冻结时的待审语句继续保留为历史状态。本接收明确解决审后采用状态，未回改任何旧件。

来源 ledger 与冻结已完整实际读回；当前作者又完整重读 156-LF 正文和 167-LF source-v2。审阅者本人读取、复核身份、引用 CA/TP 祖先的范围只按其审查自述记录，不把审阅者的读取行为写成作者新做的读取。

## 4. 采用、限制与后续

接收 CHU 的一张完整非作者 PASS；本文件零额外票，后续批次报告核对零额外票，CA/TP/CHD 零额外票。无须修订该候选数学正文。保存本接收后将核对全部绑定对象身份不变，完整读回本文件并在交接中报告其身份，避免自哈希循环。

图族度数随 \(N\) 增长，唯一循环始终为三-port；未覆盖全观测四-cycle 或三维多环 block。\(N\) 未识别成原 \(R\) 或网格尺度。一般原固定标记平均、MC9、moving tensor、三维临界性、非高斯性、全实网格唯一极限和完整共形协变都仍须另证；旧已证 fixed-R passage 保持其原范围。

本稿解析应用和有限恒等式不依赖数值或符号测试。此次只有文件读取、JSON/diff 身份和散列操作；没有数学程序实验。只新增本作者接收文件，不改任何冻结对象、其他 unit、远端或论坛。具体第 44 批的原样采用与发布收据另行记录，不在此预写成功。
